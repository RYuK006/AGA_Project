"""Collect synchronized verification data, screenshots, and analytical plots for the PDF report.

Runs:
1. Full pytest suite (`pytest -v`) and stores exact output in `report/assets/pytest_output.txt`.
2. A temporary local FastAPI/uvicorn instance on port 8011 to capture settled,
   complete Playwright screenshots across all 4 tabs and extract synchronized
   300-query benchmark data + dispatch lambda-sensitivity data.
3. High-DPI (300 DPI) matplotlib charts built strictly from the synchronized data.
"""

import json
import os
import subprocess
import sys
import time
import urllib.request

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from playwright.sync_api import sync_playwright

from dispatch.dispatch_engine import dispatch_emergency_call
from graph.city_graph import get_city_graph

ASSETS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")
os.makedirs(ASSETS_DIR, exist_ok=True)


def run_pytest_and_save() -> str:
    """Execute pytest -v and capture exact stdout/stderr."""
    pytest_exe = os.path.join(ROOT_DIR, ".venv", "Scripts", "pytest.exe")
    if not os.path.exists(pytest_exe):
        pytest_exe = sys.executable
        cmd = [pytest_exe, "-m", "pytest", "-v"]
    else:
        cmd = [pytest_exe, "-v"]

    print(f"[STEP 1] Running test suite: {' '.join(cmd)}")
    proc = subprocess.run(cmd, cwd=ROOT_DIR, capture_output=True, text=True, check=False)
    output = (proc.stdout or "") + ("\n" + proc.stderr if proc.stderr else "")
    out_path = os.path.join(ASSETS_DIR, "pytest_output.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(output.strip() + "\n")
    print(f"[INFO] Saved pytest output to {out_path} (exit code {proc.returncode})")
    if proc.returncode != 0:
        raise RuntimeError(f"Pytest failed with exit code {proc.returncode}:\n{output}")
    return output


def wait_for_server(url: str, timeout_s: float = 20.0):
    """Poll HTTP endpoint until server is ready."""
    deadline = time.time() + timeout_s
    while time.time() < deadline:
        try:
            with urllib.request.urlopen(url, timeout=2.0) as resp:
                if resp.status == 200:
                    return
        except Exception:
            time.sleep(0.4)
    raise TimeoutError(f"Server did not become ready at {url} within {timeout_s}s")


def compute_lambda_sensitivity() -> dict:
    """Evaluate hospital rankings across lambda in [0.0, 4.0] and specialties."""
    print("[STEP 2] Computing lambda sensitivity across hospital scoring parameter...")
    city, source_info = get_city_graph(force_synthetic=False, seed=42)
    lat, lon = 8.5015, 76.9520
    lambdas = [0.0, 0.5, 1.0, 1.5, 2.0, 3.0, 4.0]
    specialties = ["trauma", "cardiac", "neurology", "general"]

    sweep_by_specialty = {}
    for spec in specialties:
        rows = []
        for lam in lambdas:
            res = dispatch_emergency_call(
                graph=city,
                incident_lat_or_y=lat,
                incident_lon_or_x=lon,
                required_specialty=spec,
                lambda_param=lam,
                max_events_cap=200,
            )
            rows.append({
                "lambda": lam,
                "incident_node": res.incident_node,
                "selected_ambulance": res.selected_ambulance["name"],
                "ambulance_time_s": round(res.leg1_time_s, 1),
                "selected_hospital_id": res.selected_hospital.hospital_id,
                "selected_hospital_name": res.selected_hospital.name,
                "hospital_travel_s": round(res.leg2_time_s, 1),
                "total_mission_s": round(res.total_mission_time_s, 1),
                "selected_score": round(res.selected_hospital.total_score, 1),
                "all_hospitals": [
                    {
                        "hospital_id": h.hospital_id,
                        "name": h.name,
                        "travel_time_s": round(h.travel_time_s, 1),
                        "beds_free": h.beds_free,
                        "beds_total": h.beds_total,
                        "specialty_match": h.specialty_match,
                        "unavailability_penalty": round(h.unavailability_penalty, 1),
                        "total_score": round(h.total_score, 1),
                    }
                    for h in res.ranked_hospitals
                ],
            })
        sweep_by_specialty[spec] = rows

    payload = {
        "source_info": source_info,
        "incident_coords": [lat, lon],
        "graph_nodes": len(city.nodes),
        "graph_edges": len(city.get_edges()),
        "v_max_mps": city.v_max,
        "hospitals": getattr(city, "hospitals", []),
        "ambulances": getattr(city, "ambulances", []),
        "sweep_by_specialty": sweep_by_specialty,
    }
    out_path = os.path.join(ASSETS_DIR, "lambda_sensitivity.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2)
    print(f"[INFO] Saved lambda sensitivity data to {out_path}")
    return payload


def capture_live_ui_and_benchmark(port: int = 8011) -> dict:
    """Launch temporary uvicorn server and capture settled UI screenshots + benchmark JSON."""
    print(f"[STEP 3] Starting temporary uvicorn server on port {port}...")
    server_proc = subprocess.Popen(
        [sys.executable, "-m", "uvicorn", "app:app", "--host", "127.0.0.1", "--port", str(port)],
        cwd=ROOT_DIR,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
    )

    base_url = f"http://127.0.0.1:{port}"
    benchmark_payload = {}
    dispatch_snapshots = {}

    try:
        wait_for_server(f"{base_url}/api/toy-graph", timeout_s=25.0)
        print("[INFO] Server ready. Launching Playwright Chromium...")

        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            context = browser.new_context(viewport={"width": 1440, "height": 900}, device_scale_factor=2)
            page = context.new_page()

            page.goto(base_url, wait_until="load", timeout=30000)

            # --------------------------------------------------------
            # TAB 1: LEARN (Dijkstra completed trace + Bellman-Ford)
            # --------------------------------------------------------
            print("[INFO] Capturing Tab 1 (Dijkstra completed trace)...")
            page.wait_for_function(
                "() => { const el = document.getElementById('toy-step-counter'); return el && /Step 0 \\/ [1-9]/.test(el.textContent); }",
                timeout=15000,
            )
            step_text = page.inner_text("#toy-step-counter")
            total_steps = int(step_text.split("/")[-1].strip())
            for _ in range(total_steps):
                page.click("#btn-toy-step")
                page.wait_for_timeout(60)
            page.wait_for_timeout(600)
            page.screenshot(path=os.path.join(ASSETS_DIR, "tab1_learn_dijkstra.png"))

            print("[INFO] Capturing Tab 1 (Bellman-Ford completed trace)...")
            with page.expect_response("**/api/run-toy"):
                page.select_option("#toy-algo-select", "bellman_ford")
            page.wait_for_function(
                "() => { const el = document.getElementById('toy-step-counter'); return el && /Step 0 \\/ [1-9]/.test(el.textContent); }",
                timeout=15000,
            )
            step_text_bf = page.inner_text("#toy-step-counter")
            total_steps_bf = int(step_text_bf.split("/")[-1].strip())
            for _ in range(total_steps_bf):
                page.click("#btn-toy-step")
                page.wait_for_timeout(60)
            page.wait_for_timeout(600)
            page.screenshot(path=os.path.join(ASSETS_DIR, "tab1_learn_bellman.png"))

            # --------------------------------------------------------
            # TAB 2: CITY DISPATCH (lambda=1.0 trauma & lambda=4.0 cardiac/diversion)
            # --------------------------------------------------------
            print("[INFO] Capturing Tab 2 (City Dispatch lambda=1.0, trauma)...")
            page.click('button[data-tab="tab-dispatch"]')
            page.wait_for_timeout(1200)
            page.click("#btn-quick-incident")
            page.wait_for_timeout(300)
            with page.expect_response("**/api/dispatch") as resp_info:
                page.click("#btn-run-dispatch")
            dispatch_snapshots["trauma_lambda_1"] = resp_info.value.json()
            page.wait_for_timeout(1600)  # Let Leaflet polyline + animated frontier complete
            page.screenshot(path=os.path.join(ASSETS_DIR, "tab2_dispatch_lambda1.png"))

            print("[INFO] Capturing Tab 2 (City Dispatch lambda=4.0, neurology diversion)...")
            with page.expect_response("**/api/dispatch"):
                page.select_option("#dispatch-specialty", "neurology")
            page.wait_for_timeout(600)
            with page.expect_response("**/api/dispatch") as resp_info3:
                page.evaluate("""
                    () => {
                        const slider = document.getElementById('lambda-slider');
                        slider.value = '4.0';
                        slider.dispatchEvent(new Event('input', { bubbles: true }));
                    }
                """)
            dispatch_snapshots["neurology_lambda_4"] = resp_info3.value.json()
            page.wait_for_timeout(1600)
            page.screenshot(path=os.path.join(ASSETS_DIR, "tab2_dispatch_lambda4.png"))

            # --------------------------------------------------------
            # TAB 3: BENCHMARK (N=300 synced JSON + screenshot)
            # --------------------------------------------------------
            print("[INFO] Capturing Tab 3 (Benchmark N=300)...")
            page.click('button[data-tab="tab-benchmark"]')
            page.wait_for_timeout(500)
            with page.expect_response("**/api/benchmark", timeout=60000) as bench_resp:
                page.click("#btn-run-benchmark")
            benchmark_payload = bench_resp.value.json()
            page.wait_for_selector("#bench-tbody tr", timeout=15000)
            page.wait_for_timeout(1500)  # Let Chart.js bars finish rendering
            page.screenshot(path=os.path.join(ASSETS_DIR, "tab3_benchmark.png"))

            # --------------------------------------------------------
            # TAB 4: NEGATIVE WEIGHTS (Scenario A Credit + Scenario B Cycle)
            # --------------------------------------------------------
            print("[INFO] Capturing Tab 4 (Negative Credit Scenario A)...")
            page.click('button[data-tab="tab-negative"]')
            page.wait_for_selector("#neg-svg circle", timeout=15000)
            page.wait_for_timeout(400)
            page.click("#btn-neg-compare")
            page.wait_for_function(
                "() => document.getElementById('neg-bellman-cost').textContent.includes('11.0')",
                timeout=15000,
            )
            page.wait_for_timeout(500)
            page.screenshot(path=os.path.join(ASSETS_DIR, "tab4_negative_credit.png"))

            print("[INFO] Capturing Tab 4 (Negative Cycle Scenario B)...")
            page.select_option("#negative-scenario-select", "cycle")
            page.wait_for_timeout(400)
            page.click("#btn-neg-compare")
            page.wait_for_function(
                "() => document.getElementById('neg-cycle-alert').style.display === 'block'",
                timeout=15000,
            )
            page.wait_for_timeout(500)
            page.screenshot(path=os.path.join(ASSETS_DIR, "tab4_negative_cycle.png"))

            browser.close()
    finally:
        server_proc.terminate()
        try:
            server_proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            server_proc.kill()

    bench_path = os.path.join(ASSETS_DIR, "report_benchmark_data.json")
    with open(bench_path, "w", encoding="utf-8") as f:
        json.dump(benchmark_payload, f, indent=2)

    disp_path = os.path.join(ASSETS_DIR, "dispatch_snapshots.json")
    with open(disp_path, "w", encoding="utf-8") as f:
        json.dump(dispatch_snapshots, f, indent=2)

    print(f"[INFO] Saved synchronized benchmark JSON to {bench_path}")
    return benchmark_payload


def generate_analytical_figures(bench_data: dict, lambda_data: dict):
    """Create 300-DPI academic matplotlib figures from synchronized data."""
    print("[STEP 4] Generating analytical matplotlib plots (300 DPI)...")
    plt.rcParams.update({
        "font.family": "sans-serif",
        "font.sans-serif": ["DejaVu Sans", "Arial"],
        "axes.edgecolor": "#CBD5E1",
        "axes.linewidth": 0.9,
        "grid.color": "#E2E8F0",
        "grid.linestyle": "--",
        "grid.linewidth": 0.7,
    })

    queries = bench_data.get("queries", [])
    d_nodes = [q["dijkstra_nodes"] for q in queries]
    a_nodes = [q["astar_nodes"] for q in queries]
    d_times = [q["dijkstra_time_ms"] for q in queries]
    a_times = [q["astar_time_ms"] for q in queries]
    b_times = [q["bellman_time_ms"] for q in queries if q["bellman_time_ms"] is not None]

    # Figure 1: Nodes Expanded Histogram + Sorted Query Curve
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.0), dpi=300)
    bins = np.linspace(0, max(d_nodes) + 10, 18)
    ax1.hist(d_nodes, bins=bins, alpha=0.65, color="#4F46E5", edgecolor="#312E81", label=f"Dijkstra (Mean {bench_data['dijkstra_nodes']['mean']:.1f})")
    ax1.hist(a_nodes, bins=bins, alpha=0.72, color="#D97706", edgecolor="#92400E", label=f"A* Search (Mean {bench_data['astar_nodes']['mean']:.1f})")
    ax1.axvline(bench_data["dijkstra_nodes"]["mean"], color="#312E81", linestyle="--", linewidth=1.4)
    ax1.axvline(bench_data["astar_nodes"]["mean"], color="#92400E", linestyle="--", linewidth=1.4)
    ax1.set_title(f"Distribution of Nodes Expanded (N={bench_data['sample_size']})", fontsize=10.5, fontweight="bold", color="#0F172A")
    ax1.set_xlabel("Nodes Popped from Priority Queue", fontsize=9)
    ax1.set_ylabel("Query Count", fontsize=9)
    ax1.grid(True, axis="y", alpha=0.7)
    ax1.legend(fontsize=8)

    # Sorted comparison across all 300 queries
    paired_sorted = sorted(zip(d_nodes, a_nodes), key=lambda x: x[0])
    x_idx = np.arange(1, len(paired_sorted) + 1)
    ax2.plot(x_idx, [p[0] for p in paired_sorted], color="#4F46E5", linewidth=1.6, label="Dijkstra Nodes")
    ax2.plot(x_idx, [p[1] for p in paired_sorted], color="#D97706", linewidth=1.4, label="A* Nodes")
    ax2.fill_between(x_idx, [p[1] for p in paired_sorted], [p[0] for p in paired_sorted], color="#10B981", alpha=0.14, label=f"Pruned Search Space ({bench_data['node_reduction_ratio']}x)")
    ax2.set_title("Per-Query Expansion Comparison (Sorted by Dijkstra)", fontsize=10.5, fontweight="bold", color="#0F172A")
    ax2.set_xlabel("Query Rank (1 to 300)", fontsize=9)
    ax2.set_ylabel("Nodes Expanded", fontsize=9)
    ax2.grid(True, alpha=0.7)
    ax2.legend(fontsize=8)

    fig.tight_layout()
    fig.savefig(os.path.join(ASSETS_DIR, "fig_benchmark_nodes.png"), dpi=300)
    plt.close(fig)

    # Figure 2: Latency Comparison (Dijkstra vs A* vs Bellman-Ford)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 3.8), dpi=300)
    algos = ["Dijkstra\nO((V+E) log V)", "A* Search\n(Haversine h)", "Bellman-Ford\nO(V·E)"]
    means = [
        bench_data["dijkstra_time_ms"]["mean"],
        bench_data["astar_time_ms"]["mean"],
        bench_data["bellman_time_ms"]["mean"],
    ]
    medians = [
        bench_data["dijkstra_time_ms"]["median"],
        bench_data["astar_time_ms"]["median"],
        bench_data["bellman_time_ms"]["median"],
    ]
    x = np.arange(len(algos))
    w = 0.35
    bars1 = ax1.bar(x - w / 2, means, w, color="#1D4ED8", label="Mean (ms)")
    bars2 = ax1.bar(x + w / 2, medians, w, color="#60A5FA", label="Median (ms)")
    ax1.set_xticks(x)
    ax1.set_xticklabels(algos, fontsize=8.5)
    ax1.set_ylabel("Execution Time (ms)", fontsize=9)
    ax1.set_title("Wall-Clock Runtime: Mean vs Median (Pure Python)", fontsize=10.5, fontweight="bold", color="#0F172A")
    ax1.grid(True, axis="y", alpha=0.7)
    ax1.legend(fontsize=8)
    for b in list(bars1) + list(bars2):
        h = b.get_height()
        ax1.annotate(f"{h:.2f}", xy=(b.get_x() + b.get_width() / 2, h), xytext=(0, 3),
                     textcoords="offset points", ha="center", va="bottom", fontsize=7.5)

    # Boxplot comparing Dijkstra vs A* runtime spread (zoomed)
    ax2.boxplot([d_times, a_times], tick_labels=["Dijkstra (N=300)", "A* (N=300)"],
                patch_artist=True,
                boxprops=dict(facecolor="#EFF6FF", color="#1D4ED8"),
                medianprops=dict(color="#B91C1C", linewidth=1.6))
    ax2.set_ylabel("Execution Time (ms)", fontsize=9)
    ax2.set_title("Heap-Based SSSP Runtime Dispersion (Zoomed)", fontsize=10.5, fontweight="bold", color="#0F172A")
    ax2.grid(True, axis="y", alpha=0.7)

    fig.tight_layout()
    fig.savefig(os.path.join(ASSETS_DIR, "fig_benchmark_runtime.png"), dpi=300)
    plt.close(fig)

    # Figure 3: Lambda Sensitivity Curve (Trauma and Neurology crossover scenarios)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 3.8), dpi=300)
    palette = ["#1D4ED8", "#15803D", "#D97706", "#B91C1C"]

    for ax, spec_key, title_lbl in [
        (ax1, "trauma", "Trauma Call: Diverts HOSP_5 → HOSP_2 at λ ≥ 0.5"),
        (ax2, "neurology", "Neurology Call: Diverts HOSP_5 → HOSP_3 at λ ≥ 1.5"),
    ]:
        rows = lambda_data["sweep_by_specialty"][spec_key]
        lambdas = [r["lambda"] for r in rows]
        hospital_names = {}
        series = {}
        for row in rows:
            for h in row["all_hospitals"]:
                hid = h["hospital_id"]
                hospital_names[hid] = f"{hid} ({h['beds_free']}/{h['beds_total']} beds)"
                series.setdefault(hid, []).append(h["total_score"])
        top_ids = [h["hospital_id"] for h in rows[2]["all_hospitals"][:4]]
        for idx, hid in enumerate(top_ids):
            ax.plot(lambdas, series[hid], marker="o", linewidth=1.9, color=palette[idx % len(palette)], label=hospital_names[hid])
        ax.set_title(title_lbl, fontsize=9.8, fontweight="bold", color="#0F172A")
        ax.set_xlabel("Trade-off Weight Parameter (λ)", fontsize=8.5)
        ax.set_ylabel("Composite Score (lower = preferred)", fontsize=8.5)
        ax.grid(True, alpha=0.7)
        ax.legend(fontsize=7.3, loc="upper left")

    fig.tight_layout()
    fig.savefig(os.path.join(ASSETS_DIR, "fig_lambda_sensitivity.png"), dpi=300)
    plt.close(fig)
    print("[SUCCESS] All analytical plots generated.")


if __name__ == "__main__":
    run_pytest_and_save()
    lambda_data = compute_lambda_sensitivity()
    bench_data = capture_live_ui_and_benchmark(port=8011)
    generate_analytical_figures(bench_data, lambda_data)
    print("[DONE] All report verification assets collected in report/assets/")
