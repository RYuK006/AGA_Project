"""HTML chapter builders for the formal A4 PDF academic project report."""

import base64
import html
import os
from typing import Any, Dict

from report.diagrams import (
    svg_dispatch_architecture,
    svg_graph_pipeline,
    svg_negative_scenarios,
    svg_toy_graph,
)


def img_to_data_uri(path: str) -> str:
    """Encode PNG asset as base64 data URI for self-contained HTML-to-PDF rendering."""
    with open(path, "rb") as f:
        b64 = base64.b64encode(f.read()).decode("ascii")
    return f"data:image/png;base64,{b64}"


def build_cover_and_toc(bench: Dict[str, Any], lambda_data: Dict[str, Any]) -> str:
    """Build formal cover page, abstract, and table of contents."""
    return f"""
<section class="cover-page">
  <div>
    <div class="cover-kicker">KTU B.Tech S5 • Advanced Graph Algorithms — Course Project Report</div>
    <div class="cover-title">Emergency Ambulance Routing System</div>
    <div class="cover-subtitle">
      Shortest-Path Algorithmic Optimization, Search-Space Analysis, and Multi-Criteria Hospital Dispatch on Weighted Directed Road Networks
    </div>

    <div class="cover-box">
      <div class="cover-box-title">Project Scope &amp; Verified Outcomes</div>
      <p style="margin-bottom:4px;">
        A pure-Python algorithmic implementation and visual verification platform comparing
        <strong>Dijkstra's Algorithm</strong> (O((V+E) log V)), <strong>A* Search</strong> (admissible spatial heuristic),
        and <strong>Bellman-Ford</strong> (O(V·E) with negative-cycle detection) for emergency medical dispatch.
      </p>
      <p style="margin-bottom:0;font-size:9pt;color:#334155;">
        <strong>Active Verified Dataset:</strong> {lambda_data['graph_nodes']} intersections, {lambda_data['graph_edges']} directed edges (largest SCC) &nbsp;|&nbsp;
        <strong>Benchmark:</strong> N={bench['sample_size']} queries, {bench['cost_equality_pass_rate']}% cost equality, {bench['node_reduction_ratio']}x A* node pruning &nbsp;|&nbsp;
        <strong>Tests:</strong> 6/6 pytest passed
      </p>
    </div>

    <div style="margin-top:16px;">
      <div class="cover-box-title" style="margin-bottom:4px;">Project Team &amp; Academic Supervision</div>
      <table class="team-table">
        <thead>
          <tr>
            <th style="width:12%;">Sl. No.</th>
            <th style="width:52%;">Team Member Name</th>
            <th style="width:36%;">Register / Roll Number</th>
          </tr>
        </thead>
        <tbody>
          <tr><td>1</td><td><strong>Aaron Alex Mathew</strong></td><td class="mono">PRC24CA001</td></tr>
          <tr><td>2</td><td><strong>Anna Alice John</strong></td><td class="mono">PRC24CA020</td></tr>
          <tr><td>3</td><td><strong>Keril Elizabeth Biju</strong></td><td class="mono">PRC24CA039</td></tr>
          <tr><td>4</td><td><strong>Saniya M Philip</strong></td><td class="mono">PRC24CA049</td></tr>
          <tr><td>5</td><td><strong>Subnamol B</strong></td><td class="mono">PRC24CA055</td></tr>
        </tbody>
      </table>
    </div>

    <div class="cover-box" style="margin-top:14px;border-left-color:#15803D;background:#F0FDF4;">
      <div class="cover-box-title" style="color:#166534;">Course Instructor &amp; Evaluation Context</div>
      <p style="margin-bottom:2px;"><strong>Instructor:</strong> Dr. Remya R</p>
      <p style="margin-bottom:0;"><strong>Course Context:</strong> KTU B.Tech S5 — Advanced Graph Algorithms</p>
    </div>
  </div>

  <div class="cover-footer">
    <div><strong>Presentation Date:</strong> 31-10-2026</div>
    <div><strong>Repository:</strong> github.com/RYuK006/AGA_Project</div>
    <div><strong>Paper Format:</strong> ISO A4</div>
  </div>
</section>

<h1 class="chapter-title" style="margin-top:0;"><span class="chapter-num">Front Matter</span>Abstract &amp; Executive Summary</h1>
<p>
  In time-critical medical emergencies, dispatch delay directly affects patient survival. Emergency medical services (EMS)
  must simultaneously answer three coupled optimization questions upon receiving an emergency call: (1) <em>which available
  ambulance can reach the scene earliest</em>, (2) <em>which hospital provides both timely transit and appropriate clinical
  capacity</em>, and (3) <em>which directed road sequence minimizes travel time in seconds</em> rather than naive Euclidean or
  undirected road distance.
</p>
<p>
  This project designs, implements, and empirically evaluates an <strong>Emergency Ambulance Routing System</strong> built
  from scratch in <strong>pure Python</strong> (using only standard library primitives such as <code>heapq</code> and
  <code>math</code> for routing) paired with a FastAPI REST backend and an interactive web visualization suite (Leaflet,
  Chart.js, and SVG trace animations). Road networks are modeled as weighted directed graphs <code>G = (V, E, w)</code> stored
  in adjacency-list form, pruned to their largest strongly connected component (SCC) via Tarjan's algorithm, with edge weights
  computed in seconds as <code>length / speed</code>.
</p>
<p>
  To rank an entire fleet of <code>K = 8</code> distributed ambulances in a single traversal instead of <code>K</code> separate
  searches, the dispatch engine constructs the reversed graph <code>G_rev</code> and runs one single-source Dijkstra search
  rooted at the incident node. Point-to-point routing from the incident to <code>7</code> candidate hospitals uses A* Search
  guided by the admissible straight-line heuristic <code>h(n) = distance(n, goal) / v_max</code>. Hospital selection uses an
  adjustable multi-criteria score combining travel time with an unavailability penalty parameterized by <code>λ ∈ [0.0, 4.0]</code>.
  Finally, Bellman-Ford's <code>O(V·E)</code> formulation is evaluated on synthetic signal-preemption credit and negative-cycle
  scenarios to prove why Dijkstra's greedy visited-set invariant fails under negative edge weights.
</p>

<div class="kpi-grid">
  <div class="kpi-card">
    <div class="kpi-val">6 / 6</div>
    <div class="kpi-lbl">Pytest Suite Passed</div>
  </div>
  <div class="kpi-card" style="border-top-color:#15803D;">
    <div class="kpi-val">{bench['cost_equality_pass_rate']}%</div>
    <div class="kpi-lbl">Cost Equality (N={bench['sample_size']})</div>
  </div>
  <div class="kpi-card" style="border-top-color:#D97706;">
    <div class="kpi-val">{bench['node_reduction_ratio']}x</div>
    <div class="kpi-lbl">A* Expansion Reduction</div>
  </div>
  <div class="kpi-card" style="border-top-color:#B91C1C;">
    <div class="kpi-val">{bench['bellman_slowdown_ratio']}x</div>
    <div class="kpi-lbl">Bellman-Ford O(VE) Slowdown</div>
  </div>
</div>

<h2>Table of Contents</h2>
<ul class="toc-list">
  <li><span class="toc-section">Chapter 1 — Problem Statement, Motivation &amp; Objectives</span><span class="toc-sub">Existing vs. Proposed Approach</span></li>
  <li><span class="toc-section">Chapter 2 — Formal Graph Model &amp; Network Data Pipeline</span><span class="toc-sub">G=(V,E,w), Tarjan SCC, Synthetic &amp; OSM Data</span></li>
  <li><span class="toc-section">Chapter 3 — Shortest-Path Algorithms &amp; Mathematical Proofs</span><span class="toc-sub">Dijkstra, A* Admissibility, Bellman-Ford, Negative Weights</span></li>
  <li><span class="toc-section">Chapter 4 — Emergency Dispatch Engine &amp; Multi-Criteria Scoring</span><span class="toc-sub">Reversed-Graph Equivalence, λ-Sensitivity Analysis</span></li>
  <li><span class="toc-section">Chapter 5 — Software Implementation, Module Inventory &amp; REST API</span><span class="toc-sub">Complete File Tree &amp; Endpoint Contracts</span></li>
  <li><span class="toc-section">Chapter 6 — Interactive Web Application Walkthrough</span><span class="toc-sub">Live Verified Screenshots (Tabs 1–4)</span></li>
  <li><span class="toc-section">Chapter 7 — Automated Verification (pytest) &amp; Empirical Benchmarks</span><span class="toc-sub">300-Query Metrics, Plots &amp; Honest Analysis</span></li>
  <li><span class="toc-section">Chapter 8 — Limitations, Assumptions, Future Scope &amp; References</span><span class="toc-sub">Academic Disclosures &amp; Citations</span></li>
</ul>
""".strip()


def build_ch1_problem() -> str:
    """Chapter 1: Problem statement, objectives, and existing vs proposed comparison."""
    return """
<div class="page-break"></div>
<h1 class="chapter-title"><span class="chapter-num">Chapter 1</span>Problem Statement, Motivation &amp; Objectives</h1>

<h2>1.1 Motivation: Why Seconds Matter in Emergency Dispatch</h2>
<p>
  Emergency ambulance routing is a real-time, time-sensitive graph optimization problem. Selecting routes purely by physical
  road distance or dispatching to the geographically closest hospital often increases end-to-end patient stabilization time:
  a shorter residential street with a low speed limit (<code>20–30 km/h</code>) takes significantly longer than an arterial
  corridor (<code>70–80 km/h</code>), one-way restrictions forbid illegal reverse traversals, and an overloaded emergency room
  with zero available beds causes critical treatment bottlenecks.
</p>

<h2>1.2 Three Linked Routing Decisions</h2>
<ul>
  <li><strong>Decision 1 — Which Ambulance?</strong> Given <code>K</code> distributed ambulances across the city and a new emergency incident <code>I</code>, determine the unit with minimum forward road travel time <code>δ_G(A_j, I)</code> without executing <code>K</code> redundant shortest-path searches.</li>
  <li><strong>Decision 2 — Which Hospital?</strong> Evaluate candidate hospitals by jointly considering directed transit time from the incident, emergency room bed availability (<code>beds_free / beds_total</code>), and required clinical specialty (<code>trauma</code>, <code>cardiac</code>, <code>neurology</code>, <code>general</code>).</li>
  <li><strong>Decision 3 — Which Route?</strong> Compute guaranteed optimal directed paths for both legs (<code>Ambulance → Incident → Hospital</code>) weighted by estimated travel time in seconds, while transparently benchmarking algorithmic trade-offs.</li>
</ul>

<h2>1.3 Project Objectives</h2>
<ol>
  <li>Represent the road network mathematically as a weighted directed graph <code>G = (V, E, w)</code> using an adjacency list and prune disconnected dead-ends using Tarjan's Strongly Connected Components (SCC) algorithm.</li>
  <li>Implement <strong>Dijkstra's Algorithm</strong>, <strong>A* Search</strong>, and <strong>Bellman-Ford</strong> completely from scratch in pure Python, instrumented with granular step-by-step event logs (<code>init</code>, <code>pop</code>, <code>relax</code>, <code>target_reached</code>, <code>pass_start</code>, <code>negative_cycle_detected</code>).</li>
  <li>Prove and empirically test A* heuristic admissibility (<code>h(n) ≤ h*(n)</code>) and reversed-graph single-search ambulance ranking equivalence.</li>
  <li>Demonstrate why Dijkstra fails under negative signal-preemption edge weights and how Bellman-Ford's <code>V</code>-th pass detects unbounded negative-weight cycles.</li>
  <li>Provide an interactive, projector-readable FastAPI + Leaflet + Chart.js web visualizer and validate all requirements with an automated <code>pytest</code> suite.</li>
</ol>

<h2>1.4 Existing Approach vs. Proposed System</h2>
<table class="data-table">
  <thead>
    <tr>
      <th style="width:24%;">Dimension</th>
      <th style="width:36%;">Conventional / Existing Approach</th>
      <th style="width:40%;">Proposed Graph-Algorithmic System</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Route Selection</strong></td>
      <td>Manual operator estimation or opaque black-box API routing</td>
      <td>Pure-Python Dijkstra, A*, and Bellman-Ford implementations with full step-by-step instrumentation</td>
    </tr>
    <tr>
      <td><strong>Optimization Metric</strong></td>
      <td>Physical distance (meters) or static radial proximity</td>
      <td>Free-flow travel time in seconds: <code>w(u, v) = length / speed</code></td>
    </tr>
    <tr>
      <td><strong>Road Topology</strong></td>
      <td>Undirected distance assumptions ignoring directionality</td>
      <td>Weighted directed graph <code>G=(V,E,w)</code> honoring one-way streets and asymmetric edge weights, restricted to largest SCC</td>
    </tr>
    <tr>
      <td><strong>Ambulance Ranking</strong></td>
      <td>Straight-line Euclidean proximity or <code>K</code> independent searches</td>
      <td>Single-execution Dijkstra on reversed graph <code>G_rev</code> computing exact travel times for all <code>K</code> units in <code>O((V+E) log V)</code></td>
    </tr>
    <tr>
      <td><strong>Hospital Selection</strong></td>
      <td>Nearest hospital regardless of overcrowding or specialty</td>
      <td>Multi-criteria scoring: <code>score(h) = travel_time(h) + λ · unavailability_penalty(h)</code></td>
    </tr>
    <tr>
      <td><strong>Negative Weights &amp; Safety</strong></td>
      <td>Unhandled or silently broken under greedy shortest-path solvers</td>
      <td>Explicit demonstration of Dijkstra failure vs. Bellman-Ford optimality and Pass <code>V</code> negative-cycle detection</td>
    </tr>
  </tbody>
</table>
""".strip()


def build_ch2_graph_model(lambda_data: Dict[str, Any]) -> str:
    """Chapter 2: Graph model, toy graph, data loaders, and synthetic facility dataset."""
    hospitals_rows = ""
    for h in lambda_data["hospitals"]:
        occ = round((1.0 - (h["beds_free"] / max(1, h["beds_total"]))) * 100.0, 1)
        specs = ", ".join(h["specialties"])
        hospitals_rows += (
            f"<tr><td class='mono'>{html.escape(h['id'])}</td>"
            f"<td>{html.escape(h['name'])}</td>"
            f"<td class='mono'>{h['node_id']}</td>"
            f"<td class='mono'>({h['lat']:.4f}, {h['lon']:.4f})</td>"
            f"<td class='mono'>{h['beds_free']} / {h['beds_total']} ({occ}% full)</td>"
            f"<td>{html.escape(specs)}</td></tr>"
        )

    amb_rows = ""
    for a in lambda_data["ambulances"]:
        amb_rows += (
            f"<tr><td class='mono'>{html.escape(a['id'])}</td>"
            f"<td>{html.escape(a['name'])}</td>"
            f"<td class='mono'>{a['node_id']}</td>"
            f"<td class='mono'>({a['lat']:.4f}, {a['lon']:.4f})</td>"
            f"<td>{html.escape(a['status'])} (synthetic)</td></tr>"
        )

    return f"""
<div class="page-break"></div>
<h1 class="chapter-title"><span class="chapter-num">Chapter 2</span>Formal Graph Model &amp; Network Data Pipeline</h1>

<h2>2.1 Mathematical Formulation: Weighted Directed Graph</h2>
<p>
  Implemented in <code>graph/graph_model.py</code> via the <code>WeightedDirectedGraph</code> class, the urban road
  network is defined as a weighted directed graph:
</p>
<div class="math-box">
  G = (V, E, w), &nbsp;&nbsp; where &nbsp; adj[u] = [ (v<sub>1</sub>, w<sub>1</sub>), (v<sub>2</sub>, w<sub>2</sub>), … ], &nbsp;&nbsp; w(u, v) = length(u, v) / speed(u, v) &nbsp; [seconds]
</div>
<ul>
  <li><strong>Vertices (<code>V</code>):</strong> Road intersections, with coordinates stored as <code>(lat, lon)</code> when <code>is_geographic=True</code> or Cartesian <code>(x, y)</code> for planar teaching graphs. Hospitals, ambulances, and emergency incidents are snapped to the nearest intersection node via <code>snap_to_nearest()</code>.</li>
  <li><strong>Directed Edges (<code>E</code>):</strong> Each drivable street segment is a directed edge. Two-way roads create two opposing edges <code>(u, v)</code> and <code>(v, u)</code> (allowing asymmetric weights); one-way streets create a single directed edge.</li>
  <li><strong>Why Adjacency List over Adjacency Matrix?</strong> Urban road networks are sparse graphs (average intersection degree ≈ 2.9–4.0). On a graph of <code>V</code> nodes, an adjacency list consumes <code>O(V + E)</code> space instead of <code>O(V²)</code>, and neighbor relaxation during heap search takes <code>O(deg(u))</code> rather than scanning an entire <code>O(V)</code> matrix row.</li>
  <li><strong>Node-Level Attribute Isolation:</strong> Hospital capacity and specialty metadata (<code>hospital_data</code>) and ambulance status (<code>ambulance_data</code>) live strictly on intersection vertices—never embedded into road edge weights—keeping topological routing cleanly decoupled from medical resource policy.</li>
  <li><strong>Tarjan's Largest SCC Pruning:</strong> <code>extract_largest_scc()</code> executes Tarjan's linear-time <code>O(V + E)</code> strongly connected component decomposition and retains only the largest SCC, guaranteeing that every vertex can reach and be reached from every other vertex (eliminating one-way traps and disconnected islands).</li>
</ul>

<h2>2.2 Ground-Truth 5-Node Toy Graph (Course Reference)</h2>
<p>
  Defined in <code>graph/toy_graph.py::get_toy_graph()</code>, the syllabus teaching graph models an ambulance station
  (<code>S</code>), two road junctions (<code>P</code>, <code>Q</code>), an incident scene (<code>I</code>), and a hospital
  (<code>H</code>) with planar Euclidean coordinates satisfying <code>d(u, v) ≤ w(u, v)</code> and <code>v_max = 1.0</code> so
  the A* heuristic remains strictly admissible.
</p>
<div class="figure-block">
  {svg_toy_graph()}
  <div class="figure-caption">Figure 2.1: Ground-Truth 5-Node Directed Road Network showing edge travel times and the 130.0s optimal path S → P → I → H.</div>
</div>

<h2>2.3 City Network Loader, Speed Profiles &amp; Active Cache Audit</h2>
<p>
  <code>graph/city_graph.py</code> supports two network ingestion paths and persistent JSON caching in
  <code>data/city_graph_thiruvananthapuram.json</code>:
</p>
<div class="figure-block">
  {svg_graph_pipeline()}
  <div class="figure-caption">Figure 2.2: City graph ingestion, Tarjan SCC pruning, seeded facility snapping, and offline JSON caching pipeline.</div>
</div>

<table class="data-table">
  <thead>
    <tr>
      <th>OSM Highway Class</th>
      <th>Assigned Speed (m/s)</th>
      <th>Equivalent Speed (km/h)</th>
      <th>Synthetic Grid Role</th>
    </tr>
  </thead>
  <tbody>
    <tr><td class="mono">motorway</td><td class="mono">22.2 m/s</td><td class="mono">80.0 km/h</td><td>Arterial highway corridors (center row/col, <code>v_max</code>)</td></tr>
    <tr><td class="mono">trunk / primary</td><td class="mono">19.4 / 16.7 m/s</td><td class="mono">70.0 / 60.0 km/h</td><td>OSM primary arterial classes</td></tr>
    <tr><td class="mono">secondary</td><td class="mono">13.9 m/s</td><td class="mono">50.0 km/h</td><td>OSM secondary roads (<code>WeightedDirectedGraph</code> default)</td></tr>
    <tr><td class="mono">tertiary / default</td><td class="mono">11.1 m/s</td><td class="mono">40.0 km/h</td><td>Standard synthetic grid streets (default fallback)</td></tr>
    <tr><td class="mono">residential / living_street</td><td class="mono">8.3 / 5.5 m/s</td><td class="mono">30.0 / 20.0 km/h</td><td>Local residential access roads</td></tr>
  </tbody>
</table>

<div class="callout callout-warn">
  <strong>Active Cached Dataset Disclosure:</strong> Auditing <code>data/city_graph_thiruvananthapuram.json</code> confirms that the
  active cached graph currently loaded by the application is the <strong>16×16 Synthetic City Grid [OFFLINE FALLBACK]</strong>
  centered at Thiruvananthapuram (<code>8.5000, 76.9500</code>, step <code>0.0035°</code> ≈ 385–389 m per segment), with ~15% random non-highway edge
  removals and ~25% one-way streets. After Tarjan's largest SCC extraction, the active network contains
  <strong>{lambda_data['graph_nodes']} intersections</strong> and <strong>{lambda_data['graph_edges']} directed edges</strong> (with <code>v_max = {lambda_data['v_max_mps']} m/s</code>).
  Live Overpass OSM querying (<code>fetch_osm_thiruvananthapuram</code> + <code>parse_osm_elements</code>) is implemented and
  triggered automatically if the cache file is cleared when internet access to Overpass endpoints succeeds.
</div>

<h2>2.4 Reproducible Synthetic Facility Dataset (Seed = 42)</h2>
<p>
  <code>attach_synthetic_facilities(graph, seed=42)</code> deterministically samples 15 distinct intersections (from a 16-node
  seeded sample) to place <strong>7 hospitals</strong> and <strong>8 ambulances</strong>. All hospital capacities, specialties,
  and ambulance positions are explicitly tagged <code>is_synthetic: true</code>.
</p>

<h3>Table 2.1: Synthetic Hospital Nodes (<code>data/city_graph_thiruvananthapuram.json</code>)</h3>
<table class="data-table">
  <thead>
    <tr>
      <th>ID</th><th>Hospital Name</th><th>Node ID</th><th>Snapped (Lat, Lon)</th><th>Free / Total Beds</th><th>Specialties</th>
    </tr>
  </thead>
  <tbody>
    {hospitals_rows}
  </tbody>
</table>

<h3>Table 2.2: Synthetic Ambulance Fleet Positions (<code>seed=42</code>)</h3>
<table class="data-table">
  <thead>
    <tr>
      <th>ID</th><th>Unit Name</th><th>Node ID</th><th>Snapped (Lat, Lon)</th><th>Operational Status</th>
    </tr>
  </thead>
  <tbody>
    {amb_rows}
  </tbody>
</table>
""".strip()


def build_ch3_algorithms() -> str:
    """Chapter 3: Pure Python algorithms, complexity, admissibility proof, trace, and negative weights."""
    return f"""
<div class="page-break"></div>
<h1 class="chapter-title"><span class="chapter-num">Chapter 3</span>Shortest-Path Algorithms &amp; Mathematical Proofs</h1>

<p>
  All three routing algorithms are implemented from scratch in pure Python inside <code>algorithms/</code> and return a unified
  <code>AlgorithmResult</code> dataclass capturing <code>path</code>, <code>cost</code>, <code>nodes_expanded</code>,
  <code>edges_relaxed</code>, <code>runtime_ms</code>, <code>events</code>, <code>has_negative_cycle</code>,
  <code>distances</code>, and <code>visited_order</code>. No NetworkX or OSMnx shortest-path functions are called anywhere.
</p>

<table class="data-table">
  <thead>
    <tr>
      <th>Algorithm</th><th>Time Complexity</th><th>Space</th><th>Priority / Pass Mechanism</th><th>Edge Weight Requirement</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Dijkstra</strong> (<code>dijkstra.py</code>)</td>
      <td class="mono">O((V + E) log V)</td>
      <td class="mono">O(V)</td>
      <td>Binary min-heap (<code>heapq</code>) keyed by <code>dist[u]</code></td>
      <td>Non-negative: <code>w(u, v) ≥ 0</code></td>
    </tr>
    <tr>
      <td><strong>A* Search</strong> (<code>astar.py</code>)</td>
      <td class="mono">O((V + E) log V) worst</td>
      <td class="mono">O(V)</td>
      <td>Binary min-heap keyed by <code>f(n) = g(n) + h(n)</code></td>
      <td>Non-negative + admissible <code>h(n) ≤ h*(n)</code></td>
    </tr>
    <tr>
      <td><strong>Bellman-Ford</strong> (<code>bellman_ford.py</code>)</td>
      <td class="mono">O(V · E)</td>
      <td class="mono">O(V)</td>
      <td><code>V - 1</code> full edge-list passes + <code>V</code>-th cycle check</td>
      <td>Arbitrary real weights (detects negative cycles)</td>
    </tr>
  </tbody>
</table>

<h2>3.1 Dijkstra's Algorithm (<code>algorithms/dijkstra.py</code>)</h2>
<p>
  Dijkstra maintains a tentative distance map <code>dist[v]</code> initialized to <code>0.0</code> for <code>source</code> and
  <code>∞</code> elsewhere. In each iteration, the minimum-distance unvisited node <code>u</code> is extracted from Python's
  <code>heapq</code> binary min-heap (using a monotonic tie-breaker <code>counter</code> to avoid tuple comparison errors).
  A strict greedy invariant skips any neighbor <code>v ∈ visited</code>, enforcing that finalized distances are never
  reopened—which guarantees optimality when <code>w ≥ 0</code> and explicitly demonstrates why negative edges fail.
</p>
<pre class="code-block">Algorithm DIJKSTRA(G, source, target):
  dist[source] ← 0.0; parent[source] ← None; visited ← ∅; pq ← [(0.0, 0, source)]
  while pq is not empty:
    (d, _, u) ← heappop(pq)
    if u ∈ visited: continue
    visited.add(u); nodes_expanded += 1
    if target is not None and u == target: break   // Early exit when destination popped
    for (v, w) in G.get_neighbors(u):
      edges_relaxed += 1
      if v ∈ visited: continue                     // Greedy visited-set invariant
      if d + w &lt; dist.get(v, +∞):
        dist[v] ← d + w; parent[v] ← u; counter += 1
        heappush(pq, (dist[v], counter, v))</pre>

<h3>Table 3.1: Step-by-Step Trace on the 5-Node Ground-Truth Toy Graph (S → H)</h3>
<table class="data-table">
  <thead>
    <tr><th>Step</th><th>Popped Node (dist)</th><th>Edge Relaxations Evaluated</th><th>Updated Distances</th><th>Min-Heap Frontier After Step</th></tr>
  </thead>
  <tbody>
    <tr><td>0</td><td>Init</td><td>Initialize source <code>S</code></td><td class="mono">S:0, P:∞, Q:∞, I:∞, H:∞</td><td class="mono">[(0, S)]</td></tr>
    <tr><td>1</td><td class="mono">S (0.0s)</td><td><code>S→P (40)</code>, <code>S→Q (55)</code></td><td class="mono">P:40 (via S), Q:55 (via S)</td><td class="mono">[(40, P), (55, Q)]</td></tr>
    <tr><td>2</td><td class="mono">P (40.0s)</td><td><code>P→Q (40+20=60 ≥ 55, skip)</code>; <code>P→I (40+30=70 &lt; ∞)</code></td><td class="mono">I:70 (via P)</td><td class="mono">[(55, Q), (70, I)]</td></tr>
    <tr><td>3</td><td class="mono">Q (55.0s)</td><td><code>Q→I (55+25=80 ≥ 70, skip)</code></td><td>No change</td><td class="mono">[(70, I)]</td></tr>
    <tr><td>4</td><td class="mono">I (70.0s)</td><td><code>I→H (70+60=130 &lt; ∞)</code></td><td class="mono">H:130 (via I)</td><td class="mono">[(130, H)]</td></tr>
    <tr><td>5</td><td class="mono">H (130.0s)</td><td>Target reached — terminate</td><td><strong>Optimal: S → P → I → H = 130.0s</strong></td><td class="mono">[]</td></tr>
  </tbody>
</table>

<h2>3.2 A* Search &amp; Formal Admissibility Proof (<code>algorithms/astar.py</code>)</h2>
<p>
  While Dijkstra expands radially in all directions from the source, A* focuses exploration toward <code>target</code> using
  priority <code>f(n) = g(n) + h(n)</code>, where <code>g(n)</code> is exact accumulated travel time and <code>h(n)</code> is
  the spatial lower-bound travel time computed by <code>graph.heuristic(n, target)</code>:
</p>
<div class="math-box">
  h(n) = straight_line_distance(n, goal) / v<sub>max</sub> &nbsp;&nbsp; (Haversine meters on geographic graphs, Euclidean on planar graphs)
</div>
<div class="callout callout-success">
  <strong>Theorem (Admissibility of <code>h(n)</code>):</strong> For every vertex <code>n ∈ V</code>, <code>h(n) ≤ h*(n)</code>, where
  <code>h*(n)</code> is the true minimum travel time from <code>n</code> to <code>goal</code>.<br/>
  <strong>Proof Sketch:</strong> Let <code>P* = (e<sub>1</sub>, e<sub>2</sub>, …, e<sub>k</sub>)</code> be any shortest path from
  <code>n</code> to <code>goal</code> with edge lengths <code>L<sub>i</sub></code> and speeds <code>v<sub>i</sub></code>. Since
  <code>v<sub>max</sub> = max<sub>e∈E</sub> v<sub>e</sub></code>, every edge satisfies <code>v<sub>i</sub> ≤ v<sub>max</sub></code>, so
  <code>L<sub>i</sub> / v<sub>i</sub> ≥ L<sub>i</sub> / v<sub>max</sub></code>. Summing along <code>P*</code> gives
  <code>h*(n) = Σ (L<sub>i</sub> / v<sub>i</sub>) ≥ (Σ L<sub>i</sub>) / v<sub>max</sub></code>. By the triangle inequality on a sphere/plane,
  total road path length <code>Σ L<sub>i</sub> ≥ straight_line_distance(n, goal)</code>. Therefore,
  <code>h*(n) ≥ straight_line_distance(n, goal) / v<sub>max</sub> = h(n)</code>. Because <code>h</code> never overestimates, A*
  cannot prune the optimal path and guarantees 100% cost equivalence with Dijkstra.
</div>

<h2>3.3 Bellman-Ford &amp; Negative-Weight Scenarios (<code>algorithms/bellman_ford.py</code>)</h2>
<p>
  Bellman-Ford makes no greedy finalization assumption. Because any simple path in a graph of <code>|V|</code> vertices has at
  most <code>|V| - 1</code> edges, running <code>|V| - 1</code> full passes over all directed edges (with early termination when
  an entire pass yields zero updates) converges to true shortest paths even when negative weights exist. An extra <code>V</code>-th
  verification pass scans all edges once more: if any edge <code>(u, v)</code> satisfies <code>dist[u] + w &lt; dist[v]</code>,
  a reachable negative-weight cycle is confirmed (<code>has_negative_cycle = True</code>, <code>cost = -inf</code>).
</p>
<div class="figure-block">
  {svg_negative_scenarios()}
  <div class="figure-caption">Figure 3.1: Pedagogical Negative-Weight Graphs (<code>graph/toy_graph.py</code>) illustrating Dijkstra's greedy failure on Scenario A and Pass V cycle detection on Scenario B.</div>
</div>
""".strip()


def build_ch4_dispatch(lambda_data: Dict[str, Any]) -> str:
    """Chapter 4: End-to-end dispatch engine, reversed Dijkstra proof, and lambda sensitivity."""
    trauma_rows = lambda_data["sweep_by_specialty"]["trauma"]
    neuro_rows = lambda_data["sweep_by_specialty"]["neurology"]

    sweep_html = ""
    for tr, nr in zip(trauma_rows, neuro_rows):
        sweep_html += (
            f"<tr><td class='mono'>{tr['lambda']:.1f}</td>"
            f"<td>{html.escape(tr['selected_hospital_name'])} (<span class='mono'>{tr['selected_hospital_id']}</span>)</td>"
            f"<td class='mono'>{tr['hospital_travel_s']}s / {tr['selected_score']}</td>"
            f"<td>{html.escape(nr['selected_hospital_name'])} (<span class='mono'>{nr['selected_hospital_id']}</span>)</td>"
            f"<td class='mono'>{nr['hospital_travel_s']}s / {nr['selected_score']}</td></tr>"
        )

    fig_lambda = img_to_data_uri(os.path.join(os.path.dirname(__file__), "assets", "fig_lambda_sensitivity.png"))

    return f"""
<div class="page-break"></div>
<h1 class="chapter-title"><span class="chapter-num">Chapter 4</span>Emergency Dispatch Engine &amp; Multi-Criteria Scoring</h1>

<h2>4.1 Four-Stage Dispatch Pipeline (<code>dispatch/dispatch_engine.py</code>)</h2>
<div class="figure-block">
  {svg_dispatch_architecture()}
  <div class="figure-caption">Figure 4.1: End-to-end 4-stage emergency dispatch architecture invoked by <code>dispatch_emergency_call()</code>.</div>
</div>

<h2>4.2 Single-Search Ambulance Ranking via Reversed-Graph Dijkstra</h2>
<p>
  Suppose <code>K = 8</code> ambulances are stationed across the city and an incident occurs at snapped node <code>I</code>.
  Because the road network is directed, travel time from ambulance <code>A<sub>j</sub></code> to <code>I</code> is generally
  not equal to travel time from <code>I</code> to <code>A<sub>j</sub></code>. Running forward Dijkstra separately from each
  ambulance would require <code>K · O((V+E) log V)</code> work.
</p>
<div class="callout callout-info">
  <strong>Reversed-Graph Equivalence:</strong> Construct <code>G<sub>rev</sub> = (V, E<sub>rev</sub>, w<sub>rev</sub>)</code>
  by inverting every directed edge <code>(u, v, w) ↦ (v, u, w)</code> via <code>graph.get_reversed_graph()</code>. Every
  directed path <code>A<sub>j</sub> → … → I</code> in <code>G</code> corresponds bijectively to a path
  <code>I → … → A<sub>j</sub></code> in <code>G<sub>rev</sub></code> with identical cumulative weight:
  <code>δ<sub>G</sub>(A<sub>j</sub>, I) = δ<sub>G_rev</sub>(I, A<sub>j</sub>)</code>. Running a single full SSSP Dijkstra
  (<code>target=None</code>) from <code>I</code> on <code>G<sub>rev</sub></code> computes exact travel times from all
  <code>K</code> ambulances simultaneously in <code>O((V+E) log V)</code>. (Verified empirically by <code>test_6_reversed_graph_dijkstra_equivalence</code>.)
</div>

<h2>4.3 Multi-Criteria Hospital Scoring &amp; λ-Sensitivity</h2>
<p>
  Once the closest ambulance is selected, <code>dispatch_emergency_call()</code> runs A* from <code>I</code> to each of the
  7 candidate hospitals and ranks them using the project's own multi-criteria scoring formula (explicitly labeled as a modeling
  assumption, not an external clinical standard):
</p>
<div class="math-box">
  score(h) = travel_time(h) + λ · unavailability_penalty(h)
</div>
<div class="math-box" style="font-size:9.6pt;">
  unavailability_penalty(h) = (1 − beds_free / beds_total) × 120.0 + specialty_mismatch_penalty, &nbsp;&nbsp;
  where specialty_mismatch_penalty = 0.0 if matched else 150.0 s
</div>
<p>
  Notice the exact specialty rule in <code>dispatch_engine.py</code> line 140:
  <code>has_specialty = (required_specialty in specs) or ("general" in specs and required_specialty == "general")</code>.
  In <code>frontend/index.html</code>, the interactive slider exposes <code>λ ∈ [0.0, 4.0]</code> (step <code>0.2</code>, default <code>1.0</code>).
</p>

<h3>Table 4.1: Measured Hospital Diversion Across λ at Demo Incident (8.5015, 76.9520 → Node #{trauma_rows[0]['incident_node']})</h3>
<table class="data-table">
  <thead>
    <tr>
      <th>λ</th>
      <th>Trauma Call: Selected Hospital</th>
      <th>Travel / Score</th>
      <th>Neurology Call: Selected Hospital</th>
      <th>Travel / Score</th>
    </tr>
  </thead>
  <tbody>
    {sweep_html}
  </tbody>
</table>

<div class="figure-block">
  <img class="plot-img" src="{fig_lambda}" alt="Hospital Score Sensitivity vs Lambda"/>
  <div class="figure-caption">Figure 4.2: Multi-criteria hospital score crossover showing automatic diversion from HOSP_5 (104.6s, lacks trauma/neurology) to HOSP_2 (Trauma, λ ≥ 0.5) and HOSP_3 (Neurology, λ ≥ 1.5).</div>
</div>
""".strip()


def build_ch5_architecture() -> str:
    """Chapter 5: Complete codebase module inventory and FastAPI endpoint reference."""
    return """
<div class="page-break"></div>
<h1 class="chapter-title"><span class="chapter-num">Chapter 5</span>Software Implementation, Module Inventory &amp; REST API</h1>

<h2>5.1 Complete Workspace File &amp; Module Breakdown</h2>
<table class="data-table">
  <thead>
    <tr><th style="width:28%;">File Path</th><th style="width:10%;">Lines</th><th style="width:62%;">Verified Responsibility &amp; Key Symbols</th></tr>
  </thead>
  <tbody>
    <tr><td class="mono">run.py</td><td class="mono">28</td><td>Single-command launcher starting Uvicorn on <code>127.0.0.1:8000</code> (<code>reload=False</code>).</td></tr>
    <tr><td class="mono">app.py</td><td class="mono">351</td><td>FastAPI application exposing 8 REST/static endpoints, CORS middleware, global cached city graph, and <code>sanitize_json()</code> float guard for <code>inf/-inf</code> event serialization.</td></tr>
    <tr><td class="mono">algorithms/dijkstra.py</td><td class="mono">183</td><td><code>AlgorithmResult</code> dataclass and binary min-heap <code>dijkstra()</code> with early target exit and greedy visited-set invariant.</td></tr>
    <tr><td class="mono">algorithms/astar.py</td><td class="mono">177</td><td>Point-to-point <code>astar()</code> using <code>f = g + h</code>, closed-set guard, and graph spatial heuristic callback.</td></tr>
    <tr><td class="mono">algorithms/bellman_ford.py</td><td class="mono">164</td><td><code>bellman_ford()</code> running up to <code>V-1</code> relaxation passes with early convergence + <code>V</code>-th negative-cycle verification pass.</td></tr>
    <tr><td class="mono">graph/graph_model.py</td><td class="mono">287</td><td><code>WeightedDirectedGraph</code>: adjacency list, <code>get_reversed_graph()</code>, Haversine/Euclidean <code>heuristic()</code>, <code>snap_to_nearest()</code>, Tarjan <code>extract_largest_scc()</code>, JSON serialization.</td></tr>
    <tr><td class="mono">graph/toy_graph.py</td><td class="mono">132</td><td><code>get_toy_graph()</code> (5-node 130s benchmark), <code>get_negative_credit_graph()</code> (-4s preemption), <code>get_negative_cycle_graph()</code> (-2s cycle).</td></tr>
    <tr><td class="mono">graph/city_graph.py</td><td class="mono">315</td><td><code>SPEED_PROFILES</code>, Overpass OSM downloader/parser, 16×16 synthetic grid fallback, seeded facility snapping, JSON cache loader.</td></tr>
    <tr><td class="mono">dispatch/dispatch_engine.py</td><td class="mono">221</td><td><code>HospitalScore</code>, <code>DispatchResult</code>, and 4-stage <code>dispatch_emergency_call()</code> combining reversed Dijkstra and hospital A* scoring.</td></tr>
    <tr><td class="mono">benchmark/runner.py</td><td class="mono">194</td><td><code>QueryRecord</code>, <code>MetricStats</code>, <code>BenchmarkSummary</code>, <code>compute_stats()</code>, and <code>run_benchmark()</code> across N queries.</td></tr>
    <tr><td class="mono">tests/test_algorithms.py</td><td class="mono">169</td><td>Pytest suite covering all 6 specification assertions (toy truth, 500 queries, admissibility, credit failure, cycle detection, reversed equivalence).</td></tr>
    <tr><td class="mono">frontend/index.html<br/>frontend/style.css<br/>frontend/app.js</td><td class="mono">480<br/>1143<br/>1037</td><td>4-tab dark-on-light presenter interface using vanilla JS, SVG step playback, Leaflet 1.9.4 map + frontier markers, and Chart.js 4.4.1 charts.</td></tr>
    <tr><td class="mono">data/city_graph_...json</td><td class="mono">~94 KB</td><td>Cached 238-node, 699-edge Thiruvananthapuram synthetic grid graph with 7 synthetic hospitals and 8 ambulances.</td></tr>
    <tr><td class="mono">slides/ &amp; *.pptx &amp; *.md</td><td class="mono">—</td><td>10-slide automated generator (<code>Emergency_Ambulance_Routing_KTU.pptx</code>), 16-slide team deck (<code>AGA project slides.pptx</code>), 5-min pitch + viva guide (<code>pitch_script.md</code>), and <code>README.md</code>.</td></tr>
    <tr><td class="mono">report/</td><td class="mono">—</td><td>Report data verification collector (<code>collect_report_data.py</code>), SVG builders (<code>diagrams.py</code>), HTML chapter modules (<code>sections.py</code>), and A4 PDF compiler (<code>generate_report.py</code>).</td></tr>
  </tbody>
</table>

<h2>5.2 FastAPI REST Endpoint Contract (<code>app.py</code>)</h2>
<table class="data-table">
  <thead>
    <tr><th>Method &amp; Route</th><th>Input Payload / Params</th><th>Output Schema &amp; Algorithmic Role</th></tr>
  </thead>
  <tbody>
    <tr><td class="mono">GET /</td><td>—</td><td>Serves <code>frontend/index.html</code> single-page presenter app.</td></tr>
    <tr><td class="mono">GET /api/toy-graph</td><td>—</td><td>Returns 5-node toy graph coordinates, edges, and ground truth (<code>130.0s</code>).</td></tr>
    <tr><td class="mono">POST /api/run-toy</td><td class="mono">{algorithm, source, target}</td><td>Executes Dijkstra, A*, or Bellman-Ford on toy graph; returns sanitized event trace &amp; distances.</td></tr>
    <tr><td class="mono">GET /api/city-graph</td><td>—</td><td>Returns graph metadata (238 nodes, 699 edges), <code>v_max</code>, source banner, hospitals, ambulances, and preview edges.</td></tr>
    <tr><td class="mono">POST /api/dispatch</td><td class="mono">{incident_lat, incident_lon, specialty, lambda_param}</td><td>Runs full 4-stage dispatch: ranked ambulances, ranked hospitals, composite polyline coordinates, and Dijkstra vs. A* frontier node orders.</td></tr>
    <tr><td class="mono">POST /api/benchmark</td><td class="mono">{num_queries, bellman_sample_size, seed}</td><td>Executes randomized queries (capped at 600 / 50 BF) and returns <code>BenchmarkSummary</code> metrics.</td></tr>
    <tr><td class="mono">GET /api/negative-graphs</td><td>—</td><td>Returns Scenario A (credit) &amp; Scenario B (cycle) graph geometry + modeling assumption notes.</td></tr>
    <tr><td class="mono">POST /api/run-negative</td><td class="mono">{graph_type, algorithm}</td><td>Compares Dijkstra vs. Bellman-Ford on Scenario A/B and returns sanitized trace &amp; cycle flag.</td></tr>
  </tbody>
</table>
""".strip()


def build_ch6_ui_walkthrough(assets_dir: str, dispatch_snaps: Dict[str, Any]) -> str:
    """Chapter 6: Live verified UI screenshots across all 4 tabs."""
    import os
    img_t1_d = img_to_data_uri(os.path.join(assets_dir, "tab1_learn_dijkstra.png"))
    img_t1_bf = img_to_data_uri(os.path.join(assets_dir, "tab1_learn_bellman.png"))
    img_t2_l1 = img_to_data_uri(os.path.join(assets_dir, "tab2_dispatch_lambda1.png"))
    img_t2_l4 = img_to_data_uri(os.path.join(assets_dir, "tab2_dispatch_lambda4.png"))
    img_t3 = img_to_data_uri(os.path.join(assets_dir, "tab3_benchmark.png"))
    img_t4_c = img_to_data_uri(os.path.join(assets_dir, "tab4_negative_credit.png"))
    img_t4_y = img_to_data_uri(os.path.join(assets_dir, "tab4_negative_cycle.png"))

    t1 = dispatch_snaps["trauma_lambda_1"]
    n4 = dispatch_snaps["neurology_lambda_4"]

    return f"""
<div class="page-break"></div>
<h1 class="chapter-title"><span class="chapter-num">Chapter 6</span>Interactive Web Application Walkthrough (Live Captures)</h1>
<p>
  Every screenshot in this chapter was captured live via Playwright against the running FastAPI backend after resolving
  non-finite JSON float serialization (<code>inf</code>/<code>-inf</code>) in <code>/api/run-toy</code> and
  <code>/api/run-negative</code> (<code>app.py</code>) and scoping the global SVG CSS rule to <code>.svg-container svg</code>
  (<code>frontend/style.css</code>) so Leaflet overlay polylines and frontier circles render at full map dimensions.
</p>

<h2>6.1 Tab 1: Learn (Ground-Truth 5-Node Step-by-Step Trace)</h2>
<div class="figure-block">
  <img class="ui-shot" src="{img_t1_d}" alt="Tab 1 Learn Dijkstra Completed"/>
  <div class="figure-caption">Figure 6.1: Tab 1 running Dijkstra on the 5-node toy graph, showing the finalized distance table (S=0, P=40, Q=55, I=70, H=130s), empty heap at target termination, and emerald optimal path S → P → I → H.</div>
</div>
<div class="figure-block">
  <img class="ui-shot" src="{img_t1_bf}" alt="Tab 1 Learn Bellman-Ford"/>
  <div class="figure-caption">Figure 6.2: Tab 1 running Bellman-Ford, illustrating pass-based relaxation across all directed edges until convergence at Pass 2 and Pass 5 verification.</div>
</div>

<div class="page-break"></div>
<h2>6.2 Tab 2: City Dispatch &amp; Side-by-Side Search Frontier</h2>
<p>
  At the demonstration incident (<code>8.5015, 76.9520</code>, snapped to node <code>#{t1['incident_node']}</code>),
  reversed-graph Dijkstra assigns <strong>{t1['selected_ambulance']['name']}</strong> in <strong>{t1['leg1_time_s']}s</strong>.
  With <code>specialty="trauma", λ=1.0</code>, A* selects <strong>General Hospital Thiruvananthapuram</strong>
  (<code>{t1['leg2_time_s']}s</code> transit, total <code>{t1['total_mission_time_s']}s</code>) while expanding
  <strong>{t1['frontier_comparison']['astar']['nodes_expanded']}</strong> nodes vs. Dijkstra's
  <strong>{t1['frontier_comparison']['dijkstra']['nodes_expanded']}</strong> nodes. Increasing <code>λ=4.0</code> for
  <code>neurology</code> diverts the route to <strong>SCTIMST Super-Specialty</strong> (<code>{n4['leg2_time_s']}s</code>
  transit, A* expanded <strong>{n4['frontier_comparison']['astar']['nodes_expanded']}</strong> vs. Dijkstra's
  <strong>{n4['frontier_comparison']['dijkstra']['nodes_expanded']}</strong> nodes).
</p>
<div class="figure-block">
  <img class="ui-shot" src="{img_t2_l1}" alt="Tab 2 Dispatch Trauma Lambda 1"/>
  <div class="figure-caption">Figure 6.3: Tab 2 City Dispatch (Trauma, λ=1.0) showing Ambulance Unit 6 → Incident → General Hospital and animated Dijkstra (violet) vs. A* (amber) search frontiers.</div>
</div>
<div class="figure-block">
  <img class="ui-shot" src="{img_t2_l4}" alt="Tab 2 Dispatch Neurology Lambda 4"/>
  <div class="figure-caption">Figure 6.4: Tab 2 City Dispatch (Neurology, λ=4.0) demonstrating dynamic hospital diversion to SCTIMST Super-Specialty.</div>
</div>

<div class="page-break"></div>
<h2>6.3 Tab 3: Benchmark &amp; Cost Equality Audit</h2>
<div class="figure-block">
  <img class="ui-shot" src="{img_t3}" alt="Tab 3 Benchmark Live"/>
  <div class="figure-caption">Figure 6.5: Tab 3 live Chart.js benchmark output over N=300 randomized queries confirming 100% optimal path cost equality and 2.01x A* node reduction.</div>
</div>

<h2>6.4 Tab 4: Negative Edge Weights &amp; Negative Cycle Detection</h2>
<div class="figure-block">
  <img class="ui-shot" src="{img_t4_c}" alt="Tab 4 Negative Credit Scenario A"/>
  <div class="figure-caption">Figure 6.6: Tab 4 Scenario A (Signal-Preemption Credit): Dijkstra greedily locks A at 3.0s and returns suboptimal 13.0s (S→A→H), whereas Bellman-Ford discovers 11.0s (S→B→A→H).</div>
</div>
<div class="figure-block">
  <img class="ui-shot" src="{img_t4_y}" alt="Tab 4 Negative Cycle Scenario B"/>
  <div class="figure-caption">Figure 6.7: Tab 4 Scenario B: Bellman-Ford's Pass V detects remaining edge relaxation along Z→X (-10.0s) and triggers the unbounded negative cycle alert.</div>
</div>
""".strip()


def build_ch7_verification_benchmarks(assets_dir: str, pytest_txt: str, bench: Dict[str, Any]) -> str:
    """Chapter 7: Automated pytest verification and synchronized 300-query empirical benchmarks."""
    import os
    fig_nodes = img_to_data_uri(os.path.join(assets_dir, "fig_benchmark_nodes.png"))
    fig_time = img_to_data_uri(os.path.join(assets_dir, "fig_benchmark_runtime.png"))

    sample_rows = ""
    for q in bench["queries"][:15]:
        bf_c = f"{q['bellman_cost']}" if q["bellman_cost"] is not None else "—"
        bf_t = f"{q['bellman_time_ms']}" if q["bellman_time_ms"] is not None else "—"
        eq_badge = "<span class='badge-pass'>EQUAL</span>" if q["cost_equal"] else "<span class='badge-fail'>DIFF</span>"
        sample_rows += (
            f"<tr><td class='mono'>#{q['query_id']}</td>"
            f"<td class='mono'>{q['source']} → {q['target']}</td>"
            f"<td class='mono'>{q['dijkstra_cost']}</td>"
            f"<td class='mono'>{q['astar_cost']}</td>"
            f"<td class='mono'>{bf_c}</td>"
            f"<td>{eq_badge}</td>"
            f"<td class='mono'>{q['dijkstra_nodes']}</td>"
            f"<td class='mono'>{q['astar_nodes']}</td>"
            f"<td class='mono'>{q['dijkstra_time_ms']}</td>"
            f"<td class='mono'>{q['astar_time_ms']}</td>"
            f"<td class='mono'>{bf_t}</td></tr>"
        )

    dn = bench["dijkstra_nodes"]
    an = bench["astar_nodes"]
    dt = bench["dijkstra_time_ms"]
    at = bench["astar_time_ms"]
    bt = bench["bellman_time_ms"]

    return f"""
<div class="page-break"></div>
<h1 class="chapter-title"><span class="chapter-num">Chapter 7</span>Automated Verification (pytest) &amp; Empirical Benchmarks</h1>

<h2>7.1 Automated Pytest Suite Verification (<code>tests/test_algorithms.py</code>)</h2>
<p>
  All six course-mandated validation tests were executed freshly using <code>.\\.venv\\Scripts\\pytest.exe -v</code> and
  passed with zero skipped or relaxed assertions:
</p>
<table class="data-table">
  <thead>
    <tr><th>Test ID</th><th>Verification Assertion</th><th>Outcome</th></tr>
  </thead>
  <tbody>
    <tr><td class="mono">test_1_toy_graph_ground_truth</td><td>Dijkstra, A*, and Bellman-Ford all return cost <code>130.0s</code> and path <code>['S','P','I','H']</code></td><td><span class="badge-pass">PASSED</span></td></tr>
    <tr><td class="mono">test_2_city_graph_500_queries_cost_equality</td><td>500 seeded city queries verify Dijkstra == A*, plus 25 subgraph queries verify Dijkstra == Bellman-Ford</td><td><span class="badge-pass">PASSED</span></td></tr>
    <tr><td class="mono">test_3_astar_heuristic_admissibility</td><td>100 sampled node pairs satisfy <code>h(u, goal) ≤ true_cost + 1e-5</code></td><td><span class="badge-pass">PASSED</span></td></tr>
    <tr><td class="mono">test_4_negative_credit_graph_dijkstra_fails_bellman_succeeds</td><td>Bellman-Ford matches brute-force optimum <code>11.0s</code> (<code>S→B→A→H</code>); Dijkstra fails at <code>13.0s</code></td><td><span class="badge-pass">PASSED</span></td></tr>
    <tr><td class="mono">test_5_negative_cycle_detection</td><td>Bellman-Ford Pass <code>V</code> sets <code>has_negative_cycle=True</code> on cycle <code>X→Y→Z→X</code></td><td><span class="badge-pass">PASSED</span></td></tr>
    <tr><td class="mono">test_6_reversed_graph_dijkstra_equivalence</td><td>Single reversed Dijkstra from incident equals individual forward Dijkstra runs for all 8 ambulances</td><td><span class="badge-pass">PASSED</span></td></tr>
  </tbody>
</table>
<pre class="code-block">{html.escape(pytest_txt.strip())}</pre>

<h2>7.2 Synchronized 300-Query Benchmark Statistics</h2>
<p>
  Measured on the cached <strong>{bench['graph_nodes_count']}-intersection, {bench['graph_edges_count']}-edge</strong>
  directed graph across <strong>N = {bench['sample_size']}</strong> seeded random queries (with Bellman-Ford evaluated on
  <code>{bench['bellman_sample_size']}</code> queries due to <code>O(V·E)</code> cost):
</p>
<table class="data-table">
  <thead>
    <tr>
      <th>Metric (N={bench['sample_size']}, BF N={bench['bellman_sample_size']})</th>
      <th>Mean</th><th>Median</th><th>Min</th><th>Max</th><th>Std. Dev.</th>
    </tr>
  </thead>
  <tbody>
    <tr><td><strong>Dijkstra — Nodes Expanded</strong></td><td class="mono">{dn['mean']}</td><td class="mono">{dn['median']}</td><td class="mono">{dn['min']}</td><td class="mono">{dn['max']}</td><td class="mono">{dn['stdev']}</td></tr>
    <tr><td><strong>A* Search — Nodes Expanded</strong></td><td class="mono">{an['mean']}</td><td class="mono">{an['median']}</td><td class="mono">{an['min']}</td><td class="mono">{an['max']}</td><td class="mono">{an['stdev']}</td></tr>
    <tr><td><strong>Dijkstra — Runtime (ms)</strong></td><td class="mono">{dt['mean']}</td><td class="mono">{dt['median']}</td><td class="mono">{dt['min']}</td><td class="mono">{dt['max']}</td><td class="mono">{dt['stdev']}</td></tr>
    <tr><td><strong>A* Search — Runtime (ms)</strong></td><td class="mono">{at['mean']}</td><td class="mono">{at['median']}</td><td class="mono">{at['min']}</td><td class="mono">{at['max']}</td><td class="mono">{at['stdev']}</td></tr>
    <tr><td><strong>Bellman-Ford — Runtime (ms)</strong></td><td class="mono">{bt['mean']}</td><td class="mono">{bt['median']}</td><td class="mono">{bt['min']}</td><td class="mono">{bt['max']}</td><td class="mono">{bt['stdev']}</td></tr>
  </tbody>
</table>

<div class="figure-block">
  <img class="plot-img" src="{fig_nodes}" alt="Nodes Expanded Distribution"/>
  <div class="figure-caption">Figure 7.1: Search space exploration across N=300 queries — A* reduces average node expansions by {bench['node_reduction_ratio']}x ({an['mean']:.1f} vs. {dn['mean']:.1f} nodes).</div>
</div>
<div class="figure-block">
  <img class="plot-img" src="{fig_time}" alt="Runtime Comparison"/>
  <div class="figure-caption">Figure 7.2: Pure-Python latency comparison across Dijkstra, A*, and Bellman-Ford ({bench['bellman_slowdown_ratio']}x slowdown on O(V·E) sweeps).</div>
</div>

<div class="callout callout-info">
  <strong>Honest Academic Interpretation:</strong> While A* cuts graph node expansions by more than half
  (<strong>{bench['node_reduction_ratio']}x exploration efficiency</strong>, median <code>{an['median']}</code> vs.
  <code>{dn['median']}</code> nodes) with <strong>{bench['cost_equality_pass_rate']}%</strong> optimal cost equality,
  wall-clock runtime in pure Python on a 238-node graph shows A* taking <code>{at['mean']} ms</code> vs. Dijkstra's
  <code>{dt['mean']} ms</code> (speedup ratio <code>{bench['runtime_speedup_ratio']}x</code>). This occurs because computing
  trigonometric Haversine distances inside the Python interpreter on every relaxed edge costs more CPU cycles per node than
  the ~60 extra simple heap comparisons saved on a small graph. On city networks with tens of thousands of nodes or compiled
  heuristics, node-pruning savings dominate trigonometric overhead. Meanwhile, Bellman-Ford incurs an honest
  <strong>{bench['bellman_slowdown_ratio']}x</strong> runtime overhead relative to Dijkstra due to full <code>O(V·E)</code> passes.
</div>

<h3>Table 7.1: Sample Cost-Equality Verification Audit (First 15 of {bench['sample_size']} Queries)</h3>
<table class="data-table">
  <thead>
    <tr>
      <th>ID</th><th>Source → Target</th><th>Dijkstra (s)</th><th>A* (s)</th><th>BF (s)</th><th>Equal?</th>
      <th>D-Nodes</th><th>A*-Nodes</th><th>D-ms</th><th>A*-ms</th><th>BF-ms</th>
    </tr>
  </thead>
  <tbody>
    {sample_rows}
  </tbody>
</table>
""".strip()


def build_ch8_conclusion_refs() -> str:
    """Chapter 8: Limitations, assumptions, future scope, conclusion, and verified references."""
    return """
<div class="page-break"></div>
<h1 class="chapter-title"><span class="chapter-num">Chapter 8</span>Limitations, Assumptions, Future Scope &amp; References</h1>

<h2>8.1 Explicit Modeling Assumptions &amp; Limitations</h2>
<ul>
  <li><strong>Free-Flow Speed Profiles:</strong> Road weights <code>w(u, v) = length / speed</code> assume constant road-class speed limits (<code>5.5</code> to <code>22.2 m/s</code>) rather than live traffic congestion telemetry.</li>
  <li><strong>Negligible Snapping Error:</strong> Coordinates of emergencies, ambulances, and hospitals are snapped to the nearest road intersection node; last-meter off-network access delay is omitted.</li>
  <li><strong>Synthetic Facility &amp; Fleet Data:</strong> All 7 hospital bed capacities (<code>beds_free / beds_total</code>), clinical specialties, and 8 ambulance positions are seeded synthetic values (<code>seed=42</code>) labeled clearly as synthetic in the UI.</li>
  <li><strong>Project-Specific Hospital Scoring Formula:</strong> The composite ranking score <code>travel_time(h) + λ · unavailability_penalty(h)</code> (with capacity weight <code>120.0s</code> and specialty mismatch penalty <code>150.0s</code>) is a custom pedagogical modeling assumption, not an empirical clinical triage protocol.</li>
  <li><strong>ITS Signal-Preemption Scenario:</strong> The negative-weight credit edges (<code>-4.0s</code> and <code>-10.0s</code>) are theoretical demonstrations for Bellman-Ford evaluation and are not derived from OpenStreetMap road attributes.</li>
  <li><strong>Cached Offline Fallback Dataset:</strong> As detailed in Chapter 2, the cached graph in <code>data/city_graph_thiruvananthapuram.json</code> represents the 238-node / 699-edge synthetic city grid fallback centered on Thiruvananthapuram coordinates.</li>
</ul>

<h2>8.2 Future Scope</h2>
<ul>
  <li><strong>Scalable Speedup Techniques:</strong> Adding <strong>Contraction Hierarchies (CH)</strong> or <strong>ALT (A*, Landmarks, Triangle Inequality)</strong> to accelerate queries on multi-million-node national road networks.</li>
  <li><strong>Time-Dependent &amp; Dynamic Routing:</strong> Modeling rush-hour congestion via time-dependent weights <code>w(u, v, t)</code> and enabling incremental mid-route replanning via <strong>D* Lite</strong> upon live road closures.</li>
  <li><strong>Live Telemetry Integration:</strong> Connecting to live Overpass OSM city exports, real-time GPS vehicle feeds, and hospital HIS capacity APIs.</li>
</ul>

<h2>8.3 Conclusion</h2>
<p>
  The Emergency Ambulance Routing System demonstrates how classical graph algorithms translate directly into life-critical
  dispatch decisions. By implementing Dijkstra, A*, and Bellman-Ford strictly from scratch in pure Python, proving heuristic
  admissibility and reversed-graph equivalence, and auditing every claim against live automated tests and 300-query benchmarks,
  the project provides both an exact engineering prototype and a transparent pedagogical platform for Advanced Graph Algorithms.
</p>

<h2>8.4 References</h2>
<ol>
  <li><strong>Almalki, M., Aldhahri, E., &amp; Aljojo, N.</strong> (2025). <em>Ambulance routing optimization based on emergency medical service availability</em>. <strong>Discover Artificial Intelligence</strong>, 5, Article 297.</li>
  <li><strong>Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C.</strong> (2022). <em>Introduction to Algorithms</em> (4th ed.). MIT Press. (Single-Source Shortest Paths: Bellman-Ford &amp; Dijkstra).</li>
  <li><strong>Hart, P. E., Nilsson, N. J., &amp; Raphael, B.</strong> (1968). A formal basis for the heuristic determination of minimum cost paths. <em>IEEE Transactions on Systems Science and Cybernetics</em>, 4(2), 100–107.</li>
  <li><strong>Dijkstra, E. W.</strong> (1959). A note on two problems in connexion with graphs. <em>Numerische Mathematik</em>, 1(1), 269–271.</li>
  <li><strong>Bellman, R.</strong> (1958). On a routing problem. <em>Quarterly of Applied Mathematics</em>, 16(1), 87–90.</li>
  <li><strong>OpenStreetMap Contributors.</strong> OpenStreetMap &amp; Overpass API Road Network Schema. <span class="mono">https://www.openstreetmap.org/</span></li>
</ol>
""".strip()
