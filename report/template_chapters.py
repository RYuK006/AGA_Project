"""Template-matched Chapters 1 through 6 HTML builders for the AGA Project Report.

Follows the official Providence / KTU PBCAT504 report structure:
- Chapter 1: Introduction (1.1 Background, 1.2 Relevance, 1.3 Baseline Comparison)
- Chapter 2: Aim and Objectives (2.1 Problem Statement and Objectives, 2.2 Scope)
- Chapter 3: System Analysis (3.1 Expected Requirements, 3.2 Feasibility, 3.3 Software, 3.4 Hardware)
- Chapter 4: System Design (4.1 Architecture, 4.2 Class Diagram, 4.3 DFD & Mathematical Proofs)
- Chapter 5: Graph & Data Storage Design (5.1 Cached City Graph Schema, 5.2 Adjacency & Telemetry Schemas)
- Chapter 6: System Implementation (6.1 Technologies & REST APIs, 6.2 Core Modules)
"""

import html
import sys
import fastapi
import uvicorn
import pytest
import playwright
import matplotlib
import numpy
import requests
from importlib.metadata import version as pkg_version
from typing import Any, Dict, List

from report.diagrams import (
    svg_toy_graph,
    svg_negative_scenarios,
    svg_dispatch_architecture,
    svg_graph_pipeline,
    svg_class_diagram,
    svg_dfd_level1,
)
from report.template_helpers import AnchorRegistry


def build_ch1_introduction(reg: AnchorRegistry) -> str:
    """Chapter 1: Introduction."""
    return f"""
{reg.add_chapter(1, "INTRODUCTION", page_break=False)}

{reg.add_section("1.1 Background")}
<p>
  Emergency Medical Services (EMS) operations represent one of the highest-stakes real-time resource allocation and shortest-path optimization domains in urban systems engineering. Every minute lost between emergency call intake, ambulance mobilization, incident stabilization, and hospital admission directly lowers patient survival rates during trauma, cardiac arrest, and acute stroke events. At the algorithmic core of dispatch automation, an urban road network is not an undifferentiated Euclidean plane: it is a directed, asymmetric, weighted graph <em>G = (V, E, w)</em> comprising road intersections, divided dual carriageways, turn restrictions, one-way feeder streets, and road classes operating at strongly differing free-flow speeds.
</p>
<p>
  Conventional naive dispatch heuristics exhibit two structural weaknesses. First, selecting the ambulance or hospital closest in straight-line Haversine distance ignores bridge bottlenecks, one-way circuits, and road-class speed heterogeneity, frequently misidentifying the quickest unit. Second, routing every critical patient purely to the nearest emergency department overlooks hospital ward crowding and specialty mismatches &mdash; delivering a severe trauma patient or stroke patient rapidly to a congested or unequipped facility forces secondary inter-facility transfers that cost far more time than a short initial diversion.
</p>

{reg.add_section("1.2 Relevance")}
<p>
  Designed for the KTU B.Tech Semester S5 Project-Based Learning course <strong>PBCAT504 &ndash; Advanced Graph Algorithm</strong>, this project prioritizes algorithmic clarity, verifiable optimality guarantees, and transparent step-by-step instrumentation over black-box library abstractions. Rather than invoking high-level shortest-path library helpers (such as <code>networkx.shortest_path</code>), all three canonical pathfinding algorithms &mdash; <strong>Dijkstra&rsquo;s algorithm</strong>, <strong>A* search</strong>, and the <strong>Bellman-Ford algorithm</strong> &mdash; are engineered strictly from scratch in pure Python using only standard library primitives (<code>heapq</code> and <code>math</code>).
</p>
<p>
  Furthermore, the system demonstrates every core theoretical concept practically inside an interactive four-tab browser application: interactive state-table and heap stepping on a 5-node ground-truth graph, live dispatch with side-by-side frontier exploration comparison and dynamic hospital-crowding sensitivity (&lambda;), randomized 300-query statistical benchmarking, and explicit signal-preemption negative-weight and negative-cycle failure demonstrations.
</p>

<div class="keep-together">
{reg.add_section("1.3 Baseline Comparison with Conventional Routing")}
{reg.add_table_caption("Table 1.1", "Structural Comparison between Naive Routing and the Proposed Graph Dispatch System")}
<table class="tpl-table">
  <thead>
    <tr>
      <th>Decision Dimension</th>
      <th>Naive / Existing Heuristic Approach</th>
      <th>Proposed Graph-Algorithmic System</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Network Topology</strong></td>
      <td>Undirected segments or Euclidean distance</td>
      <td>Weighted directed graph G = (V, E, w), Largest SCC via Tarjan&rsquo;s DFS</td>
    </tr>
    <tr>
      <td><strong>Edge Cost Metric</strong></td>
      <td>Physical road length (meters)</td>
      <td>Travel time in seconds w(u, v) = length / speed</td>
    </tr>
    <tr>
      <td><strong>Fleet Selection</strong></td>
      <td>K separate searches or Euclidean proximity</td>
      <td>Single Reversed-Graph Dijkstra search on G<sub>rev</sub> in O((V+E) log V)</td>
    </tr>
    <tr>
      <td><strong>Hospital Routing</strong></td>
      <td>Closest facility ignoring ER load/specialty</td>
      <td>A* Search (h = d/v<sub>max</sub>) + Multi-Criteria Score(h) with slider &lambda;</td>
    </tr>
    <tr>
      <td><strong>Negative Weights</strong></td>
      <td>Undefined or mishandled by greedy search</td>
      <td>Bellman-Ford O(VE) with V-th Pass negative-cycle detection</td>
    </tr>
  </tbody>
</table>
</div>
""".strip()


def build_ch2_objectives(reg: AnchorRegistry) -> str:
    """Chapter 2: Aim and Objectives."""
    return f"""
{reg.add_chapter(2, "AIM AND OBJECTIVES")}

{reg.add_section("2.1 Problem Statement and Objectives")}
<p>
  <strong>Problem Statement:</strong> Given a directed urban road network graph G = (V, E, w) with non-negative travel-time weights (seconds), a fleet of K spatial ambulance units {{A<sub>1</sub>, &hellip;, A<sub>K</sub>}}, a set of M hospitals {{H<sub>1</sub>, &hellip;, H<sub>M</sub>}} with node-resident capacity and clinical specialty attributes, and an incident scene (lat, lon) arriving at time t<sub>0</sub>: determine the fastest reachable ambulance A*, the optimal receiving hospital H* balancing transit time against unavailability penalty, and the exact shortest composite mission path A* &rarr; I &rarr; H*, while rigorously verifying algorithm optimality, heuristic admissibility, and negative-weight behavior.
</p>
<p>
  To satisfy both emergency logistics requirements and the <strong>PBCAT504</strong> syllabus objectives (CO1 and CO3), the system pursues five engineering objectives:
</p>
<ol>
  <li><strong>Pure-Python Algorithm Implementation:</strong> Implement binary-heap Dijkstra, admissible-heuristic A* (<em>f = g + h</em>), and Bellman-Ford ((V&minus;1) passes + Pass V negative-cycle check) without calling any external graph shortest-path library function.</li>
  <li><strong>Mathematically Sound Graph Preprocessing:</strong> Model directional streets explicitly, compute edge travel times w(u,v) = length / speed, enforce node-level hospital metadata, and extract the largest Strongly Connected Component (SCC) via Tarjan&rsquo;s linear-time DFS.</li>
  <li><strong>Reversed-Graph Multi-Source Ambulance Dispatch:</strong> Compute exact travel times from all K = 8 ambulances to an incident vertex I via a single Dijkstra traversal on G<sub>rev</sub>, eliminating K&minus;1 redundant graph searches.</li>
  <li><strong>Tunable Multi-Criteria Hospital Selection:</strong> Combine A* transit time with an explicit project-defined unavailability penalty parameterized by slider &lambda; &isin; [0.0, 4.0], enabling real-time congestion and specialty-mismatch diversion.</li>
  <li><strong>Pedagogical Visualization &amp; Empirical Verification:</strong> Provide full step-by-step trace replay, side-by-side search frontier comparisons, automated <code>pytest</code> checks (6 core invariants), and a 300-query honest performance benchmark.</li>
</ol>

{reg.add_section("2.2 Scope")}
<p>
  <strong>Algorithmic Boundaries:</strong> To preserve strict focus on canonical graph theory for evaluator assessment, the codebase intentionally limits shortest-path solvers strictly to Dijkstra, A*, and Bellman-Ford. Advanced engineering speed-up structures such as Contraction Hierarchies, ALT Landmarks, D* Lite, Yen&rsquo;s K-shortest paths, and machine-learning travel predictors are excluded from the implementation and deferred to future enhancements.
</p>
<p>
  <strong>Data &amp; Environmental Scope:</strong> Because live OpenStreetMap Overpass mirrors can experience rate limits or offline evaluation constraints, the system automatically caches road topologies locally in JSON and provides an offline reproducible synthetic 16&times;16 city grid (238 SCC vertices, 699 directed edges) for guaranteed deterministic demonstration. All hospital capacities, clinical specialties, ambulance coordinates, and signal-preemption negative credits are explicitly disclosed as synthetic project assumptions.
</p>
""".strip()


def build_ch3_system_analysis(reg: AnchorRegistry) -> str:
    """Chapter 3: System Analysis."""
    py_ver = sys.version.split()[0]
    req_ver = requests.__version__
    pw_ver = pkg_version("playwright")

    return f"""
{reg.add_chapter(3, "SYSTEM ANALYSIS")}

{reg.add_section("3.1 Expected System Requirements")}
<p>
  Following software engineering requirements traceability, the system analysis defines seven functional requirements (REQ 1&ndash;REQ 7) and four non-functional requirements (NFR 1&ndash;NFR 4) derived directly from interactive classroom demonstration and real-time EMS dispatch workflows.
</p>

<div class="req-block">
  <div class="req-title">REQ 1: Ground-Truth 5-Node Toy Graph Execution Trace</div>
  <p>
    <em>Description:</em> The system shall construct the canonical 5-node directed graph (S, P, Q, I, H) and step through Dijkstra, A*, and Bellman-Ford sequentially with heap/pass inspection.<br>
    <em>Input:</em> Algorithm selector, Play / Step / Reset actions.<br>
    <em>Output:</em> Live distance table updates, priority queue or pass counter, and verified optimal path S &rarr; P &rarr; I &rarr; H (130.0 s).
  </p>
</div>

<div class="req-block">
  <div class="req-title">REQ 2: Road Network Ingestion, SCC Extraction, and Offline Fallback</div>
  <p>
    <em>Description:</em> The loader shall query OpenStreetMap via Overpass or load/build a deterministic 16&times;16 synthetic grid, extract its largest Strongly Connected Component via Tarjan&rsquo;s DFS, and cache the JSON locally.<br>
    <em>Input:</em> Geographic bounding box / fallback flag and RNG seed (42).<br>
    <em>Output:</em> Cached JSON topology containing strongly connected intersections, directed speed weights, and seeded facilities.
  </p>
</div>

<div class="req-block">
  <div class="req-title">REQ 3: Single-Search Reversed-Graph Ambulance Ranking</div>
  <p>
    <em>Description:</em> Upon snapping an incident coordinate (lat, lon) to the nearest road intersection I, the dispatcher shall rank all K ambulances using a single Dijkstra pass on G<sub>rev</sub>.<br>
    <em>Input:</em> Incident coordinates clicked on the interactive Leaflet map.<br>
    <em>Output:</em> Ordered ambulance list sorted by minimum directed travel time to I and optimal Leg 1 route.
  </p>
</div>

<div class="req-block">
  <div class="req-title">REQ 4: Admissible A* Search &amp; Multi-Criteria Hospital Selection</div>
  <p>
    <em>Description:</em> The engine shall execute A* from I to all candidate hospitals and rank candidates using <code>score(h) = travel_time(h) + &lambda; &middot; unavailability_penalty(h)</code>.<br>
    <em>Input:</em> Required clinical specialty and unavailability slider weight &lambda; &isin; [0.0, 4.0].<br>
    <em>Output:</em> Selected receiving hospital, score decomposition table, and Leg 2 trajectory.
  </p>
</div>

<div class="req-block">
  <div class="req-title">REQ 5: Side-by-Side Search Frontier Visualization</div>
  <p>
    <em>Description:</em> The frontend shall replay ordered node-expansion sequences for Dijkstra and A* simultaneously over the city map using color-coded markers.<br>
    <em>Input:</em> Frontier animation toggle and Replay button.<br>
    <em>Output:</em> Live explored-node counters, runtime telemetry, and clear spatial pruning visualization.
  </p>
</div>

<div class="req-block">
  <div class="req-title">REQ 6: Multi-Query Statistical Benchmarking</div>
  <p>
    <em>Description:</em> The benchmark runner shall execute N seeded randomized queries comparing Dijkstra, A*, and Bellman-Ford (subset of 25 queries), reporting cost-equality percentage and distribution summaries.<br>
    <em>Input:</em> Query count N (default 300, bounded at 600).<br>
    <em>Output:</em> Chart.js bar/distribution plots, mean/median node &amp; runtime metrics, and honest O(VE) slowdown audit.
  </p>
</div>

<div class="req-block">
  <div class="req-title">REQ 7: Negative-Weight Failure &amp; Negative-Cycle Detection</div>
  <p>
    <em>Description:</em> The system shall demonstrate Dijkstra returning a suboptimal answer on a synthetic green-wave preemption edge (&minus;4.0 s) where Bellman-Ford succeeds, plus Pass V negative-cycle trapping on an unbounded loop (&minus;2.0 s cycle).<br>
    <em>Input:</em> Scenario selector (Credit vs. Cycle) and Compare / Step controls.<br>
    <em>Output:</em> Side-by-side outcome cards, step-by-step caption log, and highlighted negative-cycle alert box.
  </p>
</div>

<p style="margin-top:8pt;"><strong>Non-Functional Requirements:</strong></p>
<ul>
  <li><strong>NFR 1 &mdash; Mathematical Correctness:</strong> All heuristic distances must satisfy h(n) &le; h*(n); A* and Dijkstra optimal path costs must agree within floating-point tolerance (&lt; 10<sup>&minus;3</sup>) on every reachable non-negative city query.</li>
  <li><strong>NFR 2 &mdash; UI Responsiveness &amp; JSON Compliance:</strong> Algorithm event logs are capped (<code>max_events=500</code> to <code>1500</code>) and sanitized via <code>sanitize_json()</code> so unreachable <code>inf</code> distances serialize safely without starving browser DOM rendering.</li>
  <li><strong>NFR 3 &mdash; Offline Determinism:</strong> Pre-cached graph files and local seeds (seed 42) allow sub-second offline boot without external network reliance during live evaluation.</li>
  <li><strong>NFR 4 &mdash; Pedagogical Transparency:</strong> All modeling assumptions (synthetic hospitals, free-flow speeds, score formula, negative preemption credits) must carry visible disclosure banners.</li>
</ul>

{reg.add_section("3.2 Feasibility Analysis")}
<p>
  <strong>Technical Feasibility:</strong> The core algorithms require zero compiled C extensions or paid proprietary GIS licenses. Standard-library Python <code>heapq</code> and trigonometric math evaluate 238-node city queries in ~0.24&ndash;0.42 ms on commodity laptops, while FastAPI asynchronously serves JSON payloads to a vanilla JavaScript frontend requiring no Node.js webpack build step.
</p>
<p>
  <strong>Operational Feasibility:</strong> Launching the entire stack requires a single command (<code>python run.py</code>), automatically loading cached network files offline. Dispatchers interact purely via standard browser controls (click-to-place incident, specialty dropdown, and single sensitivity slider &lambda;).
</p>
<p>
  <strong>Economic Feasibility:</strong> The entire software toolchain (Python, FastAPI, Uvicorn, Pytest, Leaflet, Chart.js, OpenStreetMap public schema) is 100% open-source with zero licensing or cloud-compute expenditure.
</p>

{reg.add_section("3.3 Software Requirements")}
{reg.add_table_caption("Table 3.1", "Verified Software Stack and Runtime Versions Used in Development & Verification")}
<table class="tpl-table">
  <thead>
    <tr>
      <th>Layer / Role</th>
      <th>Software Component</th>
      <th>Verified Version / Specification</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Operating System</td>
      <td>Microsoft Windows 10 / 11 (x64)</td>
      <td>Cross-platform compatible with Linux / macOS</td>
    </tr>
    <tr>
      <td>Programming Language</td>
      <td>Python</td>
      <td>Verified on Python {html.escape(py_ver)} (spec: 3.11+)</td>
    </tr>
    <tr>
      <td>Web API Framework</td>
      <td>FastAPI + Uvicorn (ASGI)</td>
      <td>FastAPI {html.escape(fastapi.__version__)}, Uvicorn {html.escape(uvicorn.__version__)}</td>
    </tr>
    <tr>
      <td>Network / Map Acquisition</td>
      <td>Requests (Overpass REST)</td>
      <td>Requests {html.escape(req_ver)} + offline JSON cache</td>
    </tr>
    <tr>
      <td>Frontend Visualization</td>
      <td>Vanilla JS + Leaflet + Chart.js</td>
      <td>HTML5 / CSS3, Leaflet 1.9.4, Chart.js 4.4.1</td>
    </tr>
    <tr>
      <td>Testing &amp; Audit Tooling</td>
      <td>Pytest, Playwright, Matplotlib, NumPy</td>
      <td>Pytest {html.escape(pytest.__version__)}, Playwright {html.escape(pw_ver)}, Matplotlib {html.escape(matplotlib.__version__)}, NumPy {html.escape(numpy.__version__)}</td>
    </tr>
  </tbody>
</table>

{reg.add_section("3.4 Hardware Requirements")}
{reg.add_table_caption("Table 3.2", "Minimum and Recommended Hardware Environment for Execution and Visual Replay")}
<table class="tpl-table">
  <thead>
    <tr>
      <th>Component</th>
      <th>Minimum Requirement</th>
      <th>Recommended Evaluation Environment</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Processor (CPU)</td>
      <td>Dual-Core x86-64 (1.8 GHz+)</td>
      <td>Quad-Core Intel i5 / AMD Ryzen 5 (2.4 GHz+)</td>
    </tr>
    <tr>
      <td>Memory (RAM)</td>
      <td>2 GB RAM</td>
      <td>8 GB+ RAM (smooth Chromium Leaflet animation)</td>
    </tr>
    <tr>
      <td>Storage Space</td>
      <td>250 MB free disk space</td>
      <td>500 MB SSD (includes Chromium Playwright binaries)</td>
    </tr>
    <tr>
      <td>Display Resolution</td>
      <td>1280 &times; 720 px</td>
      <td>1920 &times; 1080 px (side-by-side map &amp; panel)</td>
    </tr>
  </tbody>
</table>
""".strip()


def build_ch4_system_design(reg: AnchorRegistry) -> str:
    """Chapter 4: System Design (Diagrams + Formal Graph Theory & Algorithmic Proofs)."""
    return f"""
{reg.add_chapter(4, "SYSTEM DESIGN")}

{reg.add_section("4.1 Architecture Diagram")}
<p>
  Upon arrival of an emergency call at GPS coordinate (lat, lon) with clinical category and policy weight &lambda;, the backend orchestrates a deterministic four-stage pipeline implemented inside <code>dispatch/dispatch_engine.py</code>. First, Stage 0 snaps the raw geographic coordinates to the nearest vertex I &isin; V. Second, Stage 1 inverts the graph edges into G<sub>rev</sub> and executes one single-source Dijkstra search from I, determining minimum response times from all K = 8 stationary ambulances in one sweep. Third, Stage 2 evaluates A* from I to every candidate hospital H<sub>m</sub> and applies the linear trade-off score. Fourth, Stage 3&ndash;4 compares forward Dijkstra against forward A* expansions side-by-side and returns the complete two-leg path.
</p>
{reg.add_figure("Figure 4.1", "End-to-End 4-Stage Emergency Ambulance Dispatch Pipeline Architecture", svg_dispatch_architecture())}

{reg.add_section("4.2 Class Diagram")}
<p>
  The object-oriented and modular data boundaries separate spatial topology storage (<code>WeightedDirectedGraph</code>), instrumentation results (<code>AlgorithmResult</code>), pure-Python pathfinding routines (<code>algorithms</code>), multi-criteria scoring structures (<code>HospitalScore</code>, <code>DispatchResult</code>), statistical verification (<code>BenchmarkSummary</code>), and FastAPI HTTP controllers (<code>app.py</code>). Importantly, all routing modules operate purely against the neighbor iteration protocol (<code>get_neighbors</code>, <code>get_nodes</code>, <code>get_edges</code>, <code>heuristic</code>), decoupling solver logic from network loading.
</p>
{reg.add_figure("Figure 4.2", "UML Class and Module Interaction Diagram of Core Backend Architecture", svg_class_diagram())}

{reg.add_section("4.3 Data Flow & Formal Mathematical Design")}
<p>
  Figure 4.3 summarizes the Level-1 Data Flow across user interactions, JSON caches, and telemetry serialization, while Figure 4.4 illustrates how raw OpenStreetMap queries or the deterministic offline synthetic grid flow through Tarjan&rsquo;s Strongly Connected Component pruning before facility assignment.
</p>
{reg.add_figure("Figure 4.3", "Level-1 Data Flow Diagram Connecting Interactive UI, FastAPI Gateway, and Graph Engines", svg_dfd_level1())}
{reg.add_figure("Figure 4.4", "Road Network Ingestion, Tarjan SCC Extraction, Facility Placement, and JSON Caching Pipeline", svg_graph_pipeline())}

<h3 class="subsec-title">4.3.1 Formal Road Graph Model &amp; Tarjan&rsquo;s Largest SCC Guarantee</h3>
<p>
  The drivable urban road network is formalized as a directed weighted graph <strong>G = (V, E, w)</strong> where vertices v &isin; V represent road intersections (plus hospital and ambulance locations snapped to nearest vertices), and each directed arc (u, v) &isin; E encodes a drivable segment weighted strictly by expected free-flow travel time in seconds:
</p>
<div class="formula-box">
  w(u, v) = length(u, v) / speed(u, v) &nbsp;&nbsp;[seconds], &nbsp;&nbsp;&nbsp;with w(u, v) &ge; 0 on standard road networks
</div>
<p>
  Two-way streets contribute two independent opposing arcs (u, v) and (v, u), whereas one-way streets produce only a single directed edge (u, v). To prevent ambulances or patients from becoming trapped in dead-end map fragments caused by cropped bounding boxes or random edge removals, <code>WeightedDirectedGraph.extract_largest_scc()</code> executes <strong>Tarjan&rsquo;s Algorithm</strong> in O(|V| + |E|) time using single-pass depth-first discovery indices and lowlink values, preserving strictly the maximal mutually reachable subgraph.
</p>

<h3 class="subsec-title">4.3.2 Reversed-Graph Equivalence Theorem (Leg 1 Fleet Ranking)</h3>
<p>
  Construct the transposed graph G<sub>rev</sub> = (V, E<sub>rev</sub>, w<sub>rev</sub>) where (u, v) &isin; E with weight w if and only if (v, u) &isin; E<sub>rev</sub> with identical weight w. Every directed path P = &langle;v<sub>0</sub>, v<sub>1</sub>, &hellip;, v<sub>k</sub>&rangle; in G maps bijectively to the reversed directed path P<sub>rev</sub> = &langle;v<sub>k</sub>, &hellip;, v<sub>1</sub>, v<sub>0</sub>&rangle; in G<sub>rev</sub> with equal total cost. Consequently:
</p>
<div class="formula-box">
  &delta;<sub>G</sub>(A<sub>j</sub>, I) = &delta;<sub>G_rev</sub>(I, A<sub>j</sub>) &nbsp;&nbsp;&forall; j &isin; {{1, &hellip;, K}}
</div>
<p>
  Executing one un-targeted single-source Dijkstra search rooted at I on G<sub>rev</sub> simultaneously reveals the exact shortest travel time from all K = 8 ambulances to I in O((V+E) log V), avoiding K separate forward searches.
</p>

<h3 class="subsec-title">4.3.3 A* Heuristic Admissibility Proof &amp; Multi-Criteria Scoring Formula</h3>
<p>
  For point-to-point hospital routing, A* orders frontier states in its binary min-heap by f(n) = g(n) + h(n), where g(n) is the exact minimum travel time discovered from I to n and h(n) is computed by <code>WeightedDirectedGraph.heuristic(n, target)</code>:
</p>
<div class="formula-box">
  h(n) = straight_line_distance(n, goal) / v<sub>max</sub> &nbsp;&nbsp;[seconds], &nbsp;&nbsp;&nbsp;where v<sub>max</sub> = max<sub>e &isin; E</sub> speed(e)
</div>
<p>
  <strong>Proof of Admissibility:</strong> Let P* = &langle;n = u<sub>0</sub>, u<sub>1</sub>, &hellip;, u<sub>k</sub> = goal&rangle; denote the true minimum-time directed path from n to goal with length sum &Sigma;<sub>i</sub> length(u<sub>i&minus;1</sub>, u<sub>i</sub>). By the triangle inequality over geographic coordinates (Haversine metric on the sphere of radius 6,371,000 m), straight-line geodesic distance satisfies d<sub>straight</sub>(n, goal) &le; &Sigma;<sub>i</sub> length(u<sub>i&minus;1</sub>, u<sub>i</sub>). Furthermore, because every road segment obeys speed(u<sub>i&minus;1</sub>, u<sub>i</sub>) &le; v<sub>max</sub>, each step travel time satisfies length / speed &ge; length / v<sub>max</sub>. Dividing through by v<sub>max</sub> &gt; 0 establishes <strong>h(n) &le; h*(n)</strong> universally, proving A* never overestimates remaining transit time and is guaranteed optimal whenever closed nodes are never re-opened under consistent triangle inequality.
</p>
<p>
  Once A* yields exact travel time <em>travel_time(h)</em> to each hospital, <code>dispatch_emergency_call()</code> ranks hospitals using this project&rsquo;s own multi-criteria linear assumption (not drawn from external clinical guidelines):
</p>
<div class="formula-box">
  score(h) = travel_time(h) + &lambda; &middot; [(1 &minus; beds_free / beds_total) &times; 120.0 + specialty_penalty(h)]<br>
  <span style="font-size:10.2pt;">where specialty_penalty(h) = 0.0 s if specialty matches (or general requested with general ward), else 150.0 s</span>
</div>

<h3 class="subsec-title">4.3.4 Toy Graph Ground-Truth &amp; Negative-Weight Pedagogical Topologies</h3>
<p>
  Figures 4.5 and 4.6 illustrate the three pedagogical directed graphs instantiated inside <code>graph/toy_graph.py</code> to verify algorithm invariants: the 5-node ground-truth graph whose shortest S &rarr; H trajectory is S &rarr; P &rarr; I &rarr; H (130.0 s), the 4-node negative-credit graph (<em>B &rarr; A = &minus;4.0 s</em>) where Dijkstra fails due to greedy node closing (13.0 s vs. Bellman-Ford&rsquo;s true 11.0 s), and the 5-node cyclic loop (<em>X &rarr; Y &rarr; Z &rarr; X = &minus;2.0 s</em>) trapped by Bellman-Ford&rsquo;s V-th verification pass.
</p>
{reg.add_figure("Figure 4.5", "Course-Specified 5-Node Ground-Truth Toy Road Graph (Expected Optimal S -> P -> I -> H = 130.0 s)", svg_toy_graph())}
{reg.add_figure("Figure 4.6", "Synthetic Negative-Credit (Scenario A) and Negative-Cycle (Scenario B) Comparison Graphs", svg_negative_scenarios())}

{reg.add_table_caption("Table 4.1", "Theoretical Asymptotic Complexity, Heuristic Constraints, and Empirical Trade-offs")}
<table class="tpl-table">
  <thead>
    <tr>
      <th>Algorithm</th>
      <th>Time Complexity</th>
      <th>Space</th>
      <th>Negative Weights</th>
      <th>Negative Cycle Check</th>
      <th>Primary Project Role</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Dijkstra (heapq)</strong></td>
      <td>O((V + E) log V)</td>
      <td>O(V + E)</td>
      <td>No (suboptimal)</td>
      <td>No</td>
      <td>Reversed SSSP ambulance ranking &amp; baseline</td>
    </tr>
    <tr>
      <td><strong>A* Search</strong></td>
      <td>O((V + E) log V) worst</td>
      <td>O(V + E)</td>
      <td>No</td>
      <td>No</td>
      <td>Directed hospital routing &amp; frontier pruning</td>
    </tr>
    <tr>
      <td><strong>Bellman-Ford</strong></td>
      <td>O(V &middot; E)</td>
      <td>O(V + E)</td>
      <td>Yes (exact)</td>
      <td>Yes (V-th pass)</td>
      <td>Preemption credits, cycle trap &amp; cost audit</td>
    </tr>
  </tbody>
</table>
""".strip()


def build_ch5_storage_design(reg: AnchorRegistry, sens_data: Dict[str, Any]) -> str:
    """Chapter 5: Graph & Data Storage Design (adapting template DB chapter without SQL)."""
    hospitals = sens_data["hospitals"]
    ambulances = sens_data["ambulances"]

    hosp_rows = "\n".join(
        f'<tr><td><code>{html.escape(h["id"])}</code></td>'
        f'<td>{html.escape(h["name"])}</td>'
        f'<td style="text-align:center;">{h["node_id"]}</td>'
        f'<td style="text-align:center;">{h["beds_free"]} / {h["beds_total"]}</td>'
        f'<td>{html.escape(", ".join(h["specialties"]))}</td></tr>'
        for h in hospitals
    )

    amb_rows = "\n".join(
        f'<tr><td><code>{html.escape(a["id"])}</code></td>'
        f'<td>{html.escape(a["name"])}</td>'
        f'<td style="text-align:center;">{a["node_id"]}</td>'
        f'<td style="text-align:center;">({a["lat"]:.4f}, {a["lon"]:.4f})</td>'
        f'<td style="text-align:center;"><code>{html.escape(a["status"])}</code></td></tr>'
        for a in ambulances
    )

    return f"""
{reg.add_chapter(5, "GRAPH & DATA STORAGE DESIGN")}

{reg.add_section("5.1 Cached City Road-Network JSON Schema & Synthetic Facility Datasets")}
<p>
  Unlike transactional web applications backed by relational SQL tables, shortest-path graph algorithms require sub-millisecond O(1) dictionary lookups over adjacency lists rather than repeated disk-backed SQL joins. Accordingly, persistence is implemented as a self-contained structured JSON graph store at <code>data/city_graph_thiruvananthapuram.json</code> generated via <code>WeightedDirectedGraph.to_dict()</code> and rehydrated at application boot via <code>from_dict()</code>. Notice that this design stores hospital attributes exclusively on hospital nodes and never on road edges.
</p>
<p>
  In the active verified deployment on this machine, live Overpass queries fell back cleanly to the deterministic 16&times;16 synthetic city grid (<code>grid_size=16, seed=42</code>) modeling Thiruvananthapuram coordinates (8.5000&deg; N, 76.9500&deg; E) with ~15% non-highway edge removals, 25% one-way street orientation probabilities, and orthogonal high-speed arterial corridors at 22.2 m/s (80 km/h). Extracting the largest SCC via Tarjan&rsquo;s algorithm retains <strong>238 strongly connected intersections</strong> and <strong>699 directed edges</strong> with global maximum velocity <code>v_max = 22.2 m/s</code>.
</p>

{reg.add_table_caption("Table 5.1", "OSM Road-Class Free-Flow Speed Profiles Defined in graph/city_graph.py")}
<table class="tpl-table" style="font-size:10.5pt;">
  <thead>
    <tr>
      <th>OSM Road Class</th>
      <th>motorway</th>
      <th>trunk</th>
      <th>primary</th>
      <th>secondary</th>
      <th>tertiary</th>
      <th>residential / unclass.</th>
      <th>living_street</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Speed (m/s)</strong></td>
      <td class="center-text">22.2</td>
      <td class="center-text">19.4</td>
      <td class="center-text">16.7</td>
      <td class="center-text">13.9</td>
      <td class="center-text">11.1</td>
      <td class="center-text">8.3</td>
      <td class="center-text">5.5</td>
    </tr>
    <tr>
      <td><strong>Speed (km/h)</strong></td>
      <td class="center-text">~80</td>
      <td class="center-text">~70</td>
      <td class="center-text">~60</td>
      <td class="center-text">~50</td>
      <td class="center-text">~40</td>
      <td class="center-text">~30</td>
      <td class="center-text">~20</td>
    </tr>
  </tbody>
</table>

{reg.add_table_caption("Table 5.2", "Seeded Synthetic Receiving Hospitals Dataset (seed=42, Node-Attached Attributes)")}
<table class="tpl-table" style="font-size:10.5pt;">
  <thead>
    <tr>
      <th>ID</th>
      <th>Hospital Name (Synthetic Capacity)</th>
      <th>Node ID</th>
      <th>Free / Total Beds</th>
      <th>Supported Specialties</th>
    </tr>
  </thead>
  <tbody>
    {hosp_rows}
  </tbody>
</table>

{reg.add_table_caption("Table 5.3", "Seeded Synthetic Ambulance Fleet Positions (seed=42, Snapped to SCC Vertices)")}
<table class="tpl-table" style="font-size:10.5pt;">
  <thead>
    <tr>
      <th>Unit ID</th>
      <th>Fleet Label</th>
      <th>Snapped Node ID</th>
      <th>Coordinates (lat, lon)</th>
      <th>Initial Status</th>
    </tr>
  </thead>
  <tbody>
    {amb_rows}
  </tbody>
</table>

{reg.add_section("5.2 In-Memory Adjacency-List & Instrumentation Schemas")}
<p>
  At runtime, <code>WeightedDirectedGraph</code> maintains three linked dictionaries: <code>adj[u] &rarr; list[(v, weight)]</code> for O(1) outgoing neighbor traversal, <code>nodes[id] &rarr; dict</code> storing coordinates and attached facility records, and <code>edge_meta[(u, v)]</code> retaining length (meters) and speed (m/s). Both JSON disk structures and in-memory telemetry logs obey fixed field contracts summarized in Table 5.4.
</p>

{reg.add_table_caption("Table 5.4", "Core JSON & Dataclass Field Schema Across Persistence, Solvers, and Benchmarking")}
<table class="tpl-table" style="font-size:10pt;">
  <thead>
    <tr>
      <th>Data Structure / File</th>
      <th>Primary Keys / Fields</th>
      <th>Role in System</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>city_graph_...json</code></td>
      <td><code>source_info</code>, <code>graph</code> (<code>v_max</code>, <code>nodes</code>, <code>edges</code>), <code>hospitals</code>, <code>ambulances</code></td>
      <td>Offline persistence preventing repeated Overpass calls</td>
    </tr>
    <tr>
      <td><code>AlgorithmResult</code></td>
      <td><code>path</code>, <code>cost</code>, <code>nodes_expanded</code>, <code>edges_relaxed</code>, <code>runtime_ms</code>, <code>events</code>, <code>has_negative_cycle</code>, <code>distances</code>, <code>visited_order</code></td>
      <td>Uniform instrumented return envelope across Dijkstra, A*, and Bellman-Ford</td>
    </tr>
    <tr>
      <td>Step Event (<code>events[i]</code>)</td>
      <td><code>type</code> (<code>init</code> | <code>pop</code> | <code>relax</code> | <code>pass_start</code> | <code>negative_cycle_detected</code>), <code>node</code>/<code>u,v</code>, <code>heap_peek</code>, <code>caption</code></td>
      <td>Ordered discrete replay log capped at 500&ndash;1500 events for smooth UI animation</td>
    </tr>
    <tr>
      <td><code>BenchmarkSummary</code></td>
      <td><code>sample_size</code>, <code>bellman_sample_size</code>, <code>cost_equality_pass_rate</code>, <code>dijkstra_nodes</code>, <code>astar_nodes</code>, <code>node_reduction_ratio</code>, <code>queries</code></td>
      <td>Statistical aggregation of N-query randomized cost and latency audits</td>
    </tr>
  </tbody>
</table>
""".strip()


def build_ch6_implementation(reg: AnchorRegistry) -> str:
    """Chapter 6: System Implementation."""
    return f"""
{reg.add_chapter(6, "SYSTEM IMPLEMENTATION")}

{reg.add_section("6.1 Technologies and Methodologies Used")}
<p>
  <strong>Backend Algorithmic Stack:</strong> All core graph traversal and priority queue operations execute in pure Python. Both Dijkstra and A* rely on Python&rsquo;s built-in <code>heapq</code> binary min-heap keyed by <code>(priority, tie_breaker_counter, ...)</code> with lazy deletion (checking <code>if u in visited: continue</code> upon extraction). Distances that remain unreached (<code>float("inf")</code>) or diverge under negative cycles (<code>float("-inf")</code>) are safely converted by <code>sanitize_json()</code> in <code>app.py</code> before Starlette&rsquo;s strict JSON serializer emits HTTP responses.
</p>
<p>
  <strong>REST API &amp; Frontend Architecture:</strong> FastAPI mounts <code>frontend/</code> at <code>/static</code> and exposes eight endpoints linking algorithm runs directly to interactive Leaflet vector overlays and Chart.js canvases without a JavaScript compilation step. During implementation verification, a critical CSS collision where a global <code>svg {{ width: 100%; height: 100%; }}</code> rule collapsed Leaflet&rsquo;s 0&times;0-parent overlay layer was resolved by scoping rules strictly to <code>.svg-container svg</code> in <code>frontend/style.css</code>, restoring crisp polyline routes and frontier circles.
</p>

{reg.add_table_caption("Table 6.1", "Complete FastAPI REST API Endpoint Contract Implemented in app.py")}
<table class="tpl-table" style="font-size:10pt;">
  <thead>
    <tr>
      <th>Method &amp; Route</th>
      <th>Input Parameters / Payload</th>
      <th>Returned Response / Function</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>GET /</code></td>
      <td>None</td>
      <td>Serves Single-Page Application (<code>frontend/index.html</code>)</td>
    </tr>
    <tr>
      <td><code>GET /api/toy-graph</code></td>
      <td>None</td>
      <td>5-node toy graph coordinates, edges, ground truth (S&rarr;H = 130 s)</td>
    </tr>
    <tr>
      <td><code>POST /api/run-toy</code></td>
      <td><code>algorithm</code>, <code>source</code>, <code>target</code></td>
      <td>Sanitized <code>AlgorithmResult</code> + discrete step events (max 500)</td>
    </tr>
    <tr>
      <td><code>GET /api/city-graph</code></td>
      <td>None</td>
      <td>Network metadata (238 nodes, 699 edges, v<sub>max</sub>), hospitals, ambulances</td>
    </tr>
    <tr>
      <td><code>POST /api/dispatch</code></td>
      <td><code>incident_lat</code>, <code>incident_lon</code>, <code>specialty</code>, <code>lambda_param</code></td>
      <td>Full 4-stage dispatch plan, ranked tables, Leg 1/2 routes, frontier order</td>
    </tr>
    <tr>
      <td><code>POST /api/benchmark</code></td>
      <td><code>num_queries</code> (&le;600), <code>bellman_sample_size</code> (&le;50), <code>seed</code></td>
      <td>Aggregated stats, cost-equality pass rate, per-query metrics</td>
    </tr>
    <tr>
      <td><code>GET /api/negative-graphs</code></td>
      <td>None</td>
      <td>Topologies &amp; disclosure notes for Scenario A (Credit) &amp; B (Cycle)</td>
    </tr>
    <tr>
      <td><code>POST /api/run-negative</code></td>
      <td><code>graph_type</code> (<code>credit</code>|<code>cycle</code>), <code>algorithm</code></td>
      <td>Dijkstra vs. Bellman-Ford trace showing suboptimality or Pass V trap</td>
    </tr>
  </tbody>
</table>

{reg.add_section("6.2 Core Modules")}
<h3 class="subsec-title">6.2.1 Graph Model &amp; City Loader (graph/graph_model.py, graph/city_graph.py, graph/toy_graph.py)</h3>
<p>
  Encapsulates directional adjacency lists, Haversine straight-line distance in meters, admissible heuristic calculation (<code>dist / v_max</code>), coordinate snapping via <code>snap_to_nearest()</code>, edge reversal (<code>get_reversed_graph()</code>), Tarjan&rsquo;s strongly connected component filtering, Overpass API parsing, synthetic 16&times;16 grid construction, and seeded facility placement.
</p>

<h3 class="subsec-title">6.2.2 Routing Solvers (algorithms/dijkstra.py, algorithms/astar.py, algorithms/bellman_ford.py)</h3>
<p>
  Each solver accepts a graph interface object and emits an instrumented <code>AlgorithmResult</code>. Dijkstra supports optional early stopping when popping a target node or full single-source expansion when <code>target=None</code> (used during Stage 1 ambulance ranking). A* maintains both exact <code>g_score</code> and combined heap priority <code>f = tentative_g + heuristic(v, target)</code>. Bellman-Ford iterates up to <code>v_count - 1</code> passes with early convergence exit when an entire edge pass triggers zero updates, then conducts an explicit Pass V loop verifying negative-cycle freedom.
</p>

<h3 class="subsec-title">6.2.3 Dispatch Engine &amp; Benchmark Runner (dispatch/dispatch_engine.py, benchmark/runner.py)</h3>
<p>
  <code>dispatch_emergency_call()</code> integrates Stage 1 reversed Dijkstra, Stage 2 hospital A* searches with configurable penalty weight &lambda;, and Stage 3 forward solver comparison. <code>run_benchmark()</code> draws reproducible query pairs, verifies equality within <code>1e-4</code> tolerance across Dijkstra, A*, and Bellman-Ford (first 25 queries), and computes <code>mean</code>, <code>median</code>, <code>min</code>, <code>max</code>, and sample standard deviation (<code>stdev</code>).
</p>

<h3 class="subsec-title">6.2.4 Four-Tab Interactive Web Interface (frontend/index.html, frontend/app.js, frontend/style.css)</h3>
<p>
  The single-page application separates pedagogy cleanly into four visual tabs: <strong>Tab 1 (Learn)</strong> SVG graph animation with live step table; <strong>Tab 2 (City Dispatch)</strong> interactive Leaflet map with custom divIcon markers, animated explored-node frontiers, and live &lambda; slider; <strong>Tab 3 (Benchmark)</strong> dual Chart.js graphs and ground-truth equality audit table; and <strong>Tab 4 (Negative Weights)</strong> comparative cards proving greedy failure vs. Bellman-Ford resilience.
</p>
""".strip()
