"""Clean vector SVG diagram builders for the formal PDF project report.

Each diagram maps strictly to the graph structures and pipeline implemented in:
- graph/toy_graph.py
- graph/city_graph.py
- graph/graph_model.py
- dispatch/dispatch_engine.py
"""


def svg_toy_graph() -> str:
    """Return vector SVG for the 5-node ground-truth toy graph (S->P->I->H = 130s)."""
    return """
<svg viewBox="0 0 820 310" width="100%" xmlns="http://www.w3.org/2000/svg" style="background:#F8FAFC;border:1px solid #CBD5E1;border-radius:8px;">
  <defs>
    <marker id="arr-gray" viewBox="0 0 10 10" refX="26" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="#64748B"/>
    </marker>
    <marker id="arr-opt" viewBox="0 0 10 10" refX="26" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="#15803D"/>
    </marker>
  </defs>

  <!-- Edges -->
  <line x1="95" y1="155" x2="275" y2="75" stroke="#15803D" stroke-width="3.5" marker-end="url(#arr-opt)"/>
  <line x1="95" y1="155" x2="275" y2="235" stroke="#94A3B8" stroke-width="2" marker-end="url(#arr-gray)"/>
  <line x1="275" y1="75" x2="275" y2="235" stroke="#94A3B8" stroke-width="2" marker-end="url(#arr-gray)"/>
  <line x1="275" y1="75" x2="495" y2="155" stroke="#15803D" stroke-width="3.5" marker-end="url(#arr-opt)"/>
  <line x1="275" y1="235" x2="495" y2="155" stroke="#94A3B8" stroke-width="2" marker-end="url(#arr-gray)"/>
  <path d="M 495 155 Q 605 110 715 155" fill="none" stroke="#15803D" stroke-width="3.5" marker-end="url(#arr-opt)"/>
  <path d="M 715 155 Q 605 200 495 155" fill="none" stroke="#94A3B8" stroke-width="2" marker-end="url(#arr-gray)"/>

  <!-- Edge Labels -->
  <g font-family="Consolas, monospace" font-size="11.5" font-weight="700" text-anchor="middle">
    <rect x="163" y="102" width="38" height="20" rx="4" fill="#DCFCE7" stroke="#15803D"/><text x="182" y="116" fill="#166534">40s</text>
    <rect x="163" y="185" width="38" height="20" rx="4" fill="#FFFFFF" stroke="#CBD5E1"/><text x="182" y="199" fill="#334155">55s</text>
    <rect x="256" y="145" width="38" height="20" rx="4" fill="#FFFFFF" stroke="#CBD5E1"/><text x="275" y="159" fill="#334155">20s</text>
    <rect x="366" y="102" width="38" height="20" rx="4" fill="#DCFCE7" stroke="#15803D"/><text x="385" y="116" fill="#166534">30s</text>
    <rect x="366" y="185" width="38" height="20" rx="4" fill="#FFFFFF" stroke="#CBD5E1"/><text x="385" y="199" fill="#334155">25s</text>
    <rect x="586" y="112" width="38" height="20" rx="4" fill="#DCFCE7" stroke="#15803D"/><text x="605" y="126" fill="#166534">60s</text>
    <rect x="586" y="178" width="38" height="20" rx="4" fill="#FFFFFF" stroke="#CBD5E1"/><text x="605" y="192" fill="#334155">65s</text>
  </g>

  <!-- Nodes -->
  <g font-family="Segoe UI, Arial, sans-serif" text-anchor="middle">
    <circle cx="95" cy="155" r="23" fill="#DBEAFE" stroke="#1D4ED8" stroke-width="2.5"/>
    <text x="95" y="160" font-size="14" font-weight="800" fill="#0F172A">S</text>
    <text x="95" y="194" font-size="11" font-weight="600" fill="#475569">Station (S)</text>

    <circle cx="275" cy="75" r="23" fill="#DCFCE7" stroke="#15803D" stroke-width="2.5"/>
    <text x="275" y="80" font-size="14" font-weight="800" fill="#0F172A">P</text>
    <text x="275" y="42" font-size="11" font-weight="600" fill="#15803D">Junction P (d=40s)</text>

    <circle cx="275" cy="235" r="23" fill="#FFFFFF" stroke="#64748B" stroke-width="2.5"/>
    <text x="275" y="240" font-size="14" font-weight="800" fill="#0F172A">Q</text>
    <text x="275" y="274" font-size="11" font-weight="600" fill="#475569">Junction Q (d=55s)</text>

    <circle cx="495" cy="155" r="23" fill="#FEF3C7" stroke="#B45309" stroke-width="2.5"/>
    <text x="495" y="160" font-size="14" font-weight="800" fill="#0F172A">I</text>
    <text x="495" y="194" font-size="11" font-weight="600" fill="#B45309">Incident (I) (d=70s)</text>

    <circle cx="715" cy="155" r="23" fill="#BBF7D0" stroke="#15803D" stroke-width="3"/>
    <text x="715" y="160" font-size="14" font-weight="800" fill="#0F172A">H</text>
    <text x="715" y="194" font-size="11" font-weight="700" fill="#15803D">Hospital (H) (130s)</text>
  </g>

  <!-- Summary Banner -->
  <rect x="20" y="268" width="780" height="28" rx="5" fill="#EFF6FF" stroke="#BFDBFE"/>
  <text x="410" y="286" font-family="Segoe UI, Arial, sans-serif" font-size="11.5" font-weight="700" fill="#1E3A8A" text-anchor="middle">
    Optimal Path: S → P → I → H = 40 + 30 + 60 = 130.0s   |   Alt 1: S → Q → I → H = 140.0s   |   Alt 2: S → P → Q → I → H = 145.0s
  </text>
</svg>
""".strip()


def svg_negative_scenarios() -> str:
    """Return dual vector SVG showing Scenario A (Credit) and Scenario B (Negative Cycle)."""
    return """
<svg viewBox="0 0 840 315" width="100%" xmlns="http://www.w3.org/2000/svg" style="background:#F8FAFC;border:1px solid #CBD5E1;border-radius:8px;">
  <defs>
    <marker id="neg-arr" viewBox="0 0 10 10" refX="24" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="#64748B"/>
    </marker>
    <marker id="neg-arr-red" viewBox="0 0 10 10" refX="24" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="#DC2626"/>
    </marker>
  </defs>

  <!-- Divider -->
  <line x1="420" y1="15" x2="420" y2="300" stroke="#CBD5E1" stroke-dasharray="5 4" stroke-width="1.5"/>

  <!-- Titles -->
  <text x="210" y="28" font-family="Segoe UI, Arial, sans-serif" font-size="13" font-weight="800" fill="#0F172A" text-anchor="middle">Scenario A: Signal-Preemption Credit (Dijkstra Fails)</text>
  <text x="630" y="28" font-family="Segoe UI, Arial, sans-serif" font-size="13" font-weight="800" fill="#991B1B" text-anchor="middle">Scenario B: Negative-Weight Cycle (Pass V Detection)</text>

  <!-- Scenario A Edges -->
  <line x1="65" y1="145" x2="200" y2="85" stroke="#94A3B8" stroke-width="2.2" marker-end="url(#neg-arr)"/>
  <line x1="65" y1="145" x2="200" y2="205" stroke="#15803D" stroke-width="3" marker-end="url(#neg-arr)"/>
  <line x1="200" y1="205" x2="200" y2="85" stroke="#DC2626" stroke-width="2.8" stroke-dasharray="5 3" marker-end="url(#neg-arr-red)"/>
  <line x1="200" y1="85" x2="355" y2="145" stroke="#15803D" stroke-width="3" marker-end="url(#neg-arr)"/>
  <line x1="200" y1="205" x2="355" y2="145" stroke="#94A3B8" stroke-width="2.2" marker-end="url(#neg-arr)"/>

  <!-- Scenario A Labels -->
  <g font-family="Consolas, monospace" font-size="10.5" font-weight="700" text-anchor="middle">
    <rect x="112" y="99" width="38" height="18" rx="3" fill="#FFFFFF" stroke="#CBD5E1"/><text x="131" y="112" fill="#334155">+3.0s</text>
    <rect x="112" y="170" width="38" height="18" rx="3" fill="#DCFCE7" stroke="#15803D"/><text x="131" y="183" fill="#166534">+5.0s</text>
    <rect x="177" y="136" width="46" height="18" rx="3" fill="#FEE2E2" stroke="#DC2626"/><text x="200" y="149" fill="#B91C1C">-4.0s</text>
    <rect x="261" y="99" width="42" height="18" rx="3" fill="#DCFCE7" stroke="#15803D"/><text x="282" y="112" fill="#166534">+10.0s</text>
    <rect x="261" y="170" width="42" height="18" rx="3" fill="#FFFFFF" stroke="#CBD5E1"/><text x="282" y="183" fill="#334155">+20.0s</text>
  </g>

  <!-- Scenario A Nodes -->
  <g font-family="Segoe UI, Arial, sans-serif" text-anchor="middle">
    <circle cx="65" cy="145" r="19" fill="#DBEAFE" stroke="#1D4ED8" stroke-width="2.2"/><text x="65" y="150" font-size="13" font-weight="800" fill="#0F172A">S</text>
    <circle cx="200" cy="85" r="19" fill="#FFFFFF" stroke="#64748B" stroke-width="2.2"/><text x="200" y="90" font-size="13" font-weight="800" fill="#0F172A">A</text>
    <circle cx="200" cy="205" r="19" fill="#FFFFFF" stroke="#64748B" stroke-width="2.2"/><text x="200" y="210" font-size="13" font-weight="800" fill="#0F172A">B</text>
    <circle cx="355" cy="145" r="19" fill="#DCFCE7" stroke="#15803D" stroke-width="2.2"/><text x="355" y="150" font-size="13" font-weight="800" fill="#0F172A">H</text>
  </g>
  <rect x="24" y="245" width="372" height="46" rx="5" fill="#FEF2F2" stroke="#FCA5A5"/>
  <text x="210" y="263" font-family="Segoe UI, Arial, sans-serif" font-size="10.5" font-weight="700" fill="#991B1B" text-anchor="middle">Dijkstra pops A(3s) first, finalizes A, skips B→A ⇒ Returns 13.0s (WRONG)</text>
  <text x="210" y="280" font-family="Segoe UI, Arial, sans-serif" font-size="10.5" font-weight="700" fill="#15803D" text-anchor="middle">Bellman-Ford relaxes B→A in Pass 2 ⇒ S→B→A→H = 11.0s (OPTIMAL)</text>

  <!-- Scenario B Edges -->
  <line x1="465" y1="145" x2="555" y2="85" stroke="#94A3B8" stroke-width="2.2" marker-end="url(#neg-arr)"/>
  <line x1="555" y1="85" x2="675" y2="85" stroke="#94A3B8" stroke-width="2.2" marker-end="url(#neg-arr)"/>
  <line x1="675" y1="85" x2="615" y2="195" stroke="#94A3B8" stroke-width="2.2" marker-end="url(#neg-arr)"/>
  <line x1="615" y1="195" x2="555" y2="85" stroke="#DC2626" stroke-width="2.8" stroke-dasharray="5 3" marker-end="url(#neg-arr-red)"/>
  <line x1="675" y1="85" x2="780" y2="145" stroke="#94A3B8" stroke-width="2.2" marker-end="url(#neg-arr)"/>

  <!-- Scenario B Labels -->
  <g font-family="Consolas, monospace" font-size="10.5" font-weight="700" text-anchor="middle">
    <rect x="488" y="102" width="42" height="18" rx="3" fill="#FFFFFF" stroke="#CBD5E1"/><text x="509" y="115" fill="#334155">+10.0s</text>
    <rect x="595" y="75" width="38" height="18" rx="3" fill="#FFFFFF" stroke="#CBD5E1"/><text x="614" y="88" fill="#334155">+4.0s</text>
    <rect x="633" y="132" width="38" height="18" rx="3" fill="#FFFFFF" stroke="#CBD5E1"/><text x="652" y="145" fill="#334155">+4.0s</text>
    <rect x="556" y="132" width="48" height="18" rx="3" fill="#FEE2E2" stroke="#DC2626"/><text x="580" y="145" fill="#B91C1C">-10.0s</text>
    <rect x="708" y="102" width="42" height="18" rx="3" fill="#FFFFFF" stroke="#CBD5E1"/><text x="729" y="115" fill="#334155">+15.0s</text>
  </g>

  <!-- Scenario B Nodes -->
  <g font-family="Segoe UI, Arial, sans-serif" text-anchor="middle">
    <circle cx="465" cy="145" r="19" fill="#DBEAFE" stroke="#1D4ED8" stroke-width="2.2"/><text x="465" y="150" font-size="13" font-weight="800" fill="#0F172A">S</text>
    <circle cx="555" cy="85" r="19" fill="#FEE2E2" stroke="#B91C1C" stroke-width="2.2"/><text x="555" y="90" font-size="13" font-weight="800" fill="#7F1D1D">X</text>
    <circle cx="675" cy="85" r="19" fill="#FEE2E2" stroke="#B91C1C" stroke-width="2.2"/><text x="675" y="90" font-size="13" font-weight="800" fill="#7F1D1D">Y</text>
    <circle cx="615" cy="195" r="19" fill="#FEE2E2" stroke="#B91C1C" stroke-width="2.2"/><text x="615" y="200" font-size="13" font-weight="800" fill="#7F1D1D">Z</text>
    <circle cx="780" cy="145" r="19" fill="#DCFCE7" stroke="#15803D" stroke-width="2.2"/><text x="780" y="150" font-size="13" font-weight="800" fill="#0F172A">H</text>
  </g>
  <rect x="444" y="245" width="372" height="46" rx="5" fill="#FEF2F2" stroke="#EF4444"/>
  <text x="630" y="263" font-family="Segoe UI, Arial, sans-serif" font-size="10.5" font-weight="700" fill="#991B1B" text-anchor="middle">Cycle X → Y → Z → X weight sum = 4 + 4 - 10 = -2.0s &lt; 0</text>
  <text x="630" y="280" font-family="Segoe UI, Arial, sans-serif" font-size="10.5" font-weight="700" fill="#7F1D1D" text-anchor="middle">Pass V Verification catches Z→X relaxation ⇒ Flags -∞ cycle</text>
</svg>
""".strip()


def svg_dispatch_architecture() -> str:
    """Return vector SVG flowchart for the 4-stage emergency dispatch engine."""
    return """
<svg viewBox="0 0 840 250" width="100%" xmlns="http://www.w3.org/2000/svg" style="background:#F8FAFC;border:1px solid #CBD5E1;border-radius:8px;">
  <defs>
    <marker id="flow-arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 1 L 9 5 L 0 9 z" fill="#1D4ED8"/>
    </marker>
  </defs>

  <!-- Stage 0 -->
  <rect x="20" y="38" width="170" height="145" rx="8" fill="#FFFFFF" stroke="#DC2626" stroke-width="2"/>
  <rect x="20" y="38" width="170" height="28" rx="8" fill="#DC2626"/>
  <text x="105" y="56" font-family="Segoe UI, Arial, sans-serif" font-size="11" font-weight="800" fill="#FFFFFF" text-anchor="middle">STAGE 0: INCIDENT SNAP</text>
  <text x="105" y="88" font-family="Segoe UI, Arial, sans-serif" font-size="10.5" fill="#0F172A" text-anchor="middle">Emergency Call (lat, lon)</text>
  <text x="105" y="108" font-family="Consolas, monospace" font-size="10" fill="#475569" text-anchor="middle">snap_to_nearest()</text>
  <text x="105" y="130" font-family="Segoe UI, Arial, sans-serif" font-size="10" fill="#475569" text-anchor="middle">Maps GPS to nearest</text>
  <text x="105" y="145" font-family="Segoe UI, Arial, sans-serif" font-size="10" fill="#475569" text-anchor="middle">intersection node I ∈ V</text>
  <text x="105" y="168" font-family="Segoe UI, Arial, sans-serif" font-size="9.5" font-weight="700" fill="#B91C1C" text-anchor="middle">+ Specialty &amp; λ Param</text>

  <line x1="190" y1="110" x2="220" y2="110" stroke="#1D4ED8" stroke-width="2.2" marker-end="url(#flow-arr)"/>

  <!-- Stage 1 -->
  <rect x="225" y="38" width="185" height="145" rx="8" fill="#FFFFFF" stroke="#1D4ED8" stroke-width="2"/>
  <rect x="225" y="38" width="185" height="28" rx="8" fill="#1D4ED8"/>
  <text x="317" y="56" font-family="Segoe UI, Arial, sans-serif" font-size="11" font-weight="800" fill="#FFFFFF" text-anchor="middle">STAGE 1: FLEET RANKING</text>
  <text x="317" y="88" font-family="Segoe UI, Arial, sans-serif" font-size="10.5" font-weight="700" fill="#1E3A8A" text-anchor="middle">Reversed-Graph Dijkstra</text>
  <text x="317" y="108" font-family="Consolas, monospace" font-size="9.8" fill="#475569" text-anchor="middle">G_rev = reverse(G)</text>
  <text x="317" y="126" font-family="Consolas, monospace" font-size="9.8" fill="#475569" text-anchor="middle">dijkstra(G_rev, source=I)</text>
  <text x="317" y="148" font-family="Segoe UI, Arial, sans-serif" font-size="10" fill="#334155" text-anchor="middle">1 search ranks all K=8 units</text>
  <text x="317" y="168" font-family="Segoe UI, Arial, sans-serif" font-size="9.5" font-weight="700" fill="#1D4ED8" text-anchor="middle">O((V+E) log V) → Leg 1</text>

  <line x1="410" y1="110" x2="440" y2="110" stroke="#1D4ED8" stroke-width="2.2" marker-end="url(#flow-arr)"/>

  <!-- Stage 2 -->
  <rect x="445" y="38" width="185" height="145" rx="8" fill="#FFFFFF" stroke="#D97706" stroke-width="2"/>
  <rect x="445" y="38" width="185" height="28" rx="8" fill="#D97706"/>
  <text x="537" y="56" font-family="Segoe UI, Arial, sans-serif" font-size="11" font-weight="800" fill="#FFFFFF" text-anchor="middle">STAGE 2: HOSPITAL A*</text>
  <text x="537" y="88" font-family="Segoe UI, Arial, sans-serif" font-size="10.5" font-weight="700" fill="#92400E" text-anchor="middle">A* + Multi-Criteria Score</text>
  <text x="537" y="108" font-family="Consolas, monospace" font-size="9.8" fill="#475569" text-anchor="middle">astar(G, I, H_m)</text>
  <text x="537" y="128" font-family="Segoe UI, Arial, sans-serif" font-size="9.8" fill="#334155" text-anchor="middle">score(h) = T(h) + λ·P(h)</text>
  <text x="537" y="148" font-family="Segoe UI, Arial, sans-serif" font-size="9.8" fill="#334155" text-anchor="middle">P(h): bed ratio + specialty</text>
  <text x="537" y="168" font-family="Segoe UI, Arial, sans-serif" font-size="9.5" font-weight="700" fill="#B45309" text-anchor="middle">h(n) = dist / v_max ≤ h*(n)</text>

  <line x1="630" y1="110" x2="660" y2="110" stroke="#1D4ED8" stroke-width="2.2" marker-end="url(#flow-arr)"/>

  <!-- Stage 3 & 4 -->
  <rect x="665" y="38" width="155" height="145" rx="8" fill="#FFFFFF" stroke="#15803D" stroke-width="2"/>
  <rect x="665" y="38" width="155" height="28" rx="8" fill="#15803D"/>
  <text x="742" y="56" font-family="Segoe UI, Arial, sans-serif" font-size="11" font-weight="800" fill="#FFFFFF" text-anchor="middle">STAGE 3–4: DISPATCH</text>
  <text x="742" y="88" font-family="Segoe UI, Arial, sans-serif" font-size="10.5" font-weight="700" fill="#166534" text-anchor="middle">Composite Route</text>
  <text x="742" y="110" font-family="Segoe UI, Arial, sans-serif" font-size="10" fill="#334155" text-anchor="middle">Leg 1: Amb* → Incident</text>
  <text x="742" y="128" font-family="Segoe UI, Arial, sans-serif" font-size="10" fill="#334155" text-anchor="middle">Leg 2: Incident → Hosp*</text>
  <text x="742" y="148" font-family="Segoe UI, Arial, sans-serif" font-size="10" fill="#334155" text-anchor="middle">+ Frontier Comparison</text>
  <text x="742" y="168" font-family="Segoe UI, Arial, sans-serif" font-size="9.5" font-weight="700" fill="#15803D" text-anchor="middle">(Dijkstra vs A* Visited)</text>

  <!-- Bottom note -->
  <rect x="20" y="202" width="800" height="32" rx="5" fill="#EFF6FF" stroke="#BFDBFE"/>
  <text x="420" y="222" font-family="Segoe UI, Arial, sans-serif" font-size="11" font-weight="600" fill="#1E3A8A" text-anchor="middle">
    Equivalence Property: δ_G(Ambulance_j, I) = δ_G_rev(I, Ambulance_j) — eliminates K−1 redundant graph searches on directed road networks.
  </text>
</svg>
""".strip()


def svg_graph_pipeline() -> str:
    """Return vector SVG showing OSM / Synthetic Fallback and Tarjan SCC construction."""
    return """
<svg viewBox="0 0 840 160" width="100%" xmlns="http://www.w3.org/2000/svg" style="background:#F8FAFC;border:1px solid #CBD5E1;border-radius:8px;">
  <defs>
    <marker id="gp-arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 1 L 9 5 L 0 9 z" fill="#475569"/>
    </marker>
  </defs>

  <rect x="18" y="24" width="175" height="52" rx="6" fill="#DBEAFE" stroke="#1D4ED8" stroke-width="1.6"/>
  <text x="105" y="46" font-family="Segoe UI, Arial, sans-serif" font-size="10.5" font-weight="700" fill="#1E3A8A" text-anchor="middle">1A. Live Overpass OSM API</text>
  <text x="105" y="63" font-family="Consolas, monospace" font-size="9" fill="#334155" text-anchor="middle">fetch_osm_thiruvananthapuram()</text>

  <rect x="18" y="88" width="175" height="52" rx="6" fill="#FEF3C7" stroke="#D97706" stroke-width="1.6"/>
  <text x="105" y="110" font-family="Segoe UI, Arial, sans-serif" font-size="10.5" font-weight="700" fill="#92400E" text-anchor="middle">1B. Offline Synthetic Grid</text>
  <text x="105" y="127" font-family="Consolas, monospace" font-size="9" fill="#334155" text-anchor="middle">16×16 Grid, 15% drop [ACTIVE]</text>

  <line x1="193" y1="50" x2="230" y2="78" stroke="#475569" stroke-width="1.8" marker-end="url(#gp-arr)"/>
  <line x1="193" y1="114" x2="230" y2="88" stroke="#475569" stroke-width="1.8" marker-end="url(#gp-arr)"/>

  <rect x="235" y="45" width="175" height="72" rx="6" fill="#FFFFFF" stroke="#475569" stroke-width="1.8"/>
  <text x="322" y="68" font-family="Segoe UI, Arial, sans-serif" font-size="11" font-weight="700" fill="#0F172A" text-anchor="middle">2. Tarjan's Largest SCC</text>
  <text x="322" y="86" font-family="Consolas, monospace" font-size="9.5" fill="#475569" text-anchor="middle">extract_largest_scc()</text>
  <text x="322" y="103" font-family="Segoe UI, Arial, sans-serif" font-size="9.5" fill="#15803D" font-weight="700" text-anchor="middle">238 Nodes, 699 Directed Edges</text>

  <line x1="410" y1="81" x2="445" y2="81" stroke="#475569" stroke-width="1.8" marker-end="url(#gp-arr)"/>

  <rect x="450" y="45" width="180" height="72" rx="6" fill="#FFFFFF" stroke="#475569" stroke-width="1.8"/>
  <text x="540" y="68" font-family="Segoe UI, Arial, sans-serif" font-size="11" font-weight="700" fill="#0F172A" text-anchor="middle">3. Seeded Facilities (s=42)</text>
  <text x="540" y="86" font-family="Segoe UI, Arial, sans-serif" font-size="9.5" fill="#475569" text-anchor="middle">7 Hospitals (node metadata)</text>
  <text x="540" y="103" font-family="Segoe UI, Arial, sans-serif" font-size="9.5" fill="#475569" text-anchor="middle">8 Ambulances (node metadata)</text>

  <line x1="630" y1="81" x2="665" y2="81" stroke="#475569" stroke-width="1.8" marker-end="url(#gp-arr)"/>

  <rect x="670" y="45" width="152" height="72" rx="6" fill="#DCFCE7" stroke="#15803D" stroke-width="1.8"/>
  <text x="746" y="68" font-family="Segoe UI, Arial, sans-serif" font-size="11" font-weight="700" fill="#166534" text-anchor="middle">4. Offline JSON Cache</text>
  <text x="746" y="86" font-family="Consolas, monospace" font-size="8.5" fill="#334155" text-anchor="middle">city_graph_...json</text>
  <text x="746" y="103" font-family="Segoe UI, Arial, sans-serif" font-size="9.5" fill="#166534" text-anchor="middle">Zero-Latency Reload</text>
</svg>
""".strip()
