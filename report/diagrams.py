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
<svg viewBox="0 0 820 335" width="100%" xmlns="http://www.w3.org/2000/svg" style="background:#F8FAFC;border:1px solid #CBD5E1;border-radius:8px;">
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

    <circle cx="275" cy="230" r="23" fill="#FFFFFF" stroke="#64748B" stroke-width="2.5"/>
    <text x="275" y="235" font-size="14" font-weight="800" fill="#0F172A">Q</text>
    <text x="275" y="269" font-size="11" font-weight="600" fill="#475569">Junction Q (d=55s)</text>

    <circle cx="495" cy="155" r="23" fill="#FEF3C7" stroke="#B45309" stroke-width="2.5"/>
    <text x="495" y="160" font-size="14" font-weight="800" fill="#0F172A">I</text>
    <text x="495" y="194" font-size="11" font-weight="600" fill="#B45309">Incident (I) (d=70s)</text>

    <circle cx="715" cy="155" r="23" fill="#BBF7D0" stroke="#15803D" stroke-width="3"/>
    <text x="715" y="160" font-size="14" font-weight="800" fill="#0F172A">H</text>
    <text x="715" y="194" font-size="11" font-weight="700" fill="#15803D">Hospital (H) (130s)</text>
  </g>

  <!-- Summary Banner -->
  <rect x="20" y="290" width="780" height="28" rx="5" fill="#EFF6FF" stroke="#BFDBFE"/>
  <text x="410" y="308" font-family="Segoe UI, Arial, sans-serif" font-size="11.5" font-weight="700" fill="#1E3A8A" text-anchor="middle">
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


def svg_class_diagram() -> str:
    """Return UML Class & Module Interaction SVG mapped strictly to repository code."""
    return """
<svg viewBox="0 0 840 405" width="100%" xmlns="http://www.w3.org/2000/svg" style="background:#FFFFFF;border:1px solid #94A3B8;border-radius:4px;">
  <defs>
    <marker id="uml-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 1 L 9 5 L 0 9 z" fill="#334155"/>
    </marker>
    <marker id="uml-open" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 1.5 L 8 5 L 0 8.5" fill="none" stroke="#1D4ED8" stroke-width="1.5"/>
    </marker>
  </defs>

  <!-- WeightedDirectedGraph -->
  <rect x="20" y="20" width="265" height="195" fill="#F8FAFC" stroke="#1E3A8A" stroke-width="1.6"/>
  <rect x="20" y="20" width="265" height="28" fill="#1E3A8A"/>
  <text x="152" y="38" font-family="Times New Roman, serif" font-size="12" font-weight="700" fill="#FFFFFF" text-anchor="middle">WeightedDirectedGraph</text>
  <line x1="20" y1="112" x2="285" y2="112" stroke="#CBD5E1" stroke-width="1"/>
  <g font-family="Consolas, monospace" font-size="9.2" fill="#0F172A">
    <text x="28" y="64">+ adj: Dict[Any, List[(Any, float)]]</text>
    <text x="28" y="78">+ nodes: Dict[Any, Dict[str, Any]]</text>
    <text x="28" y="92">+ edge_meta: Dict[(u,v), Dict]</text>
    <text x="28" y="105">+ v_max: float  (max speed m/s)</text>
    <text x="28" y="128">+ add_node() / add_edge()</text>
    <text x="28" y="142">+ get_neighbors(u) / get_edges()</text>
    <text x="28" y="156">+ get_reversed_graph()</text>
    <text x="28" y="170">+ extract_largest_scc() [Tarjan]</text>
    <text x="28" y="184">+ heuristic(u, target) [d / v_max]</text>
    <text x="28" y="198">+ snap_to_nearest(lat, lon)</text>
    <text x="28" y="210">+ to_dict() / from_dict()</text>
  </g>

  <!-- AlgorithmResult -->
  <rect x="315" y="20" width="235" height="150" fill="#F8FAFC" stroke="#0F766E" stroke-width="1.6"/>
  <rect x="315" y="20" width="235" height="28" fill="#0F766E"/>
  <text x="432" y="38" font-family="Times New Roman, serif" font-size="12" font-weight="700" fill="#FFFFFF" text-anchor="middle">&lt;&lt;dataclass&gt;&gt; AlgorithmResult</text>
  <g font-family="Consolas, monospace" font-size="9.2" fill="#0F172A">
    <text x="323" y="64">+ path: List[Any]</text>
    <text x="323" y="78">+ cost: float</text>
    <text x="323" y="92">+ nodes_expanded: int</text>
    <text x="323" y="106">+ edges_relaxed: int</text>
    <text x="323" y="120">+ runtime_ms: float</text>
    <text x="323" y="134">+ events: List[Dict[str, Any]]</text>
    <text x="323" y="148">+ has_negative_cycle: bool</text>
    <text x="323" y="162">+ distances / visited_order</text>
  </g>

  <!-- Routing Algorithms Module -->
  <rect x="580" y="20" width="240" height="130" fill="#EFF6FF" stroke="#1D4ED8" stroke-width="1.6"/>
  <rect x="580" y="20" width="240" height="28" fill="#1D4ED8"/>
  <text x="700" y="38" font-family="Times New Roman, serif" font-size="12" font-weight="700" fill="#FFFFFF" text-anchor="middle">algorithms.* (Pure Python)</text>
  <g font-family="Consolas, monospace" font-size="9.2" fill="#0F172A">
    <text x="588" y="64">+ dijkstra(G, s, t, max_events)</text>
    <text x="588" y="80">+ astar(G, s, t, heuristic_func)</text>
    <text x="588" y="96">+ bellman_ford(G, s, t)</text>
    <text x="588" y="114" fill="#475569">Uses heapq &amp; math only</text>
    <text x="588" y="128" fill="#475569">Emits step logs for UI replay</text>
    <text x="588" y="142" fill="#475569">Zero NetworkX routing calls</text>
  </g>

  <!-- Dispatch Engine & Dataclasses -->
  <rect x="20" y="245" width="295" height="142" fill="#FFFBEB" stroke="#B45309" stroke-width="1.6"/>
  <rect x="20" y="245" width="295" height="28" fill="#B45309"/>
  <text x="167" y="263" font-family="Times New Roman, serif" font-size="12" font-weight="700" fill="#FFFFFF" text-anchor="middle">dispatch_engine &amp; DispatchResult</text>
  <g font-family="Consolas, monospace" font-size="9.2" fill="#0F172A">
    <text x="28" y="288">+ dispatch_emergency_call(G, lat, lon, λ)</text>
    <text x="28" y="304">+ incident_node: Any</text>
    <text x="28" y="318">+ ranked_ambulances: List[Dict]</text>
    <text x="28" y="332">+ ranked_hospitals: List[HospitalScore]</text>
    <text x="28" y="346">+ leg1_path / leg2_path / total_mission_s</text>
    <text x="28" y="360">+ dijkstra_forward_result: AlgorithmResult</text>
    <text x="28" y="374">+ astar_forward_result: AlgorithmResult</text>
  </g>

  <!-- HospitalScore -->
  <rect x="340" y="245" width="225" height="142" fill="#F8FAFC" stroke="#64748B" stroke-width="1.5"/>
  <rect x="340" y="245" width="225" height="28" fill="#475569"/>
  <text x="452" y="263" font-family="Times New Roman, serif" font-size="12" font-weight="700" fill="#FFFFFF" text-anchor="middle">&lt;&lt;dataclass&gt;&gt; HospitalScore</text>
  <g font-family="Consolas, monospace" font-size="9.2" fill="#0F172A">
    <text x="348" y="288">+ hospital_id / name / node_id</text>
    <text x="348" y="303">+ travel_time_s: float</text>
    <text x="348" y="318">+ beds_free / beds_total / occupancy</text>
    <text x="348" y="333">+ specialty_match: bool</text>
    <text x="348" y="348">+ unavailability_penalty: float</text>
    <text x="348" y="363">+ total_score: float</text>
    <text x="348" y="378">+ path / astar_stats</text>
  </g>

  <!-- Benchmark & FastAPI Layer -->
  <rect x="590" y="245" width="230" height="142" fill="#F0FDF4" stroke="#15803D" stroke-width="1.6"/>
  <rect x="590" y="245" width="230" height="28" fill="#15803D"/>
  <text x="705" y="263" font-family="Times New Roman, serif" font-size="12" font-weight="700" fill="#FFFFFF" text-anchor="middle">Benchmark &amp; FastAPI (app.py)</text>
  <g font-family="Consolas, monospace" font-size="9.2" fill="#0F172A">
    <text x="598" y="288">+ run_benchmark(G, N=300, bf=25)</text>
    <text x="598" y="303">+ BenchmarkSummary / MetricStats</text>
    <text x="598" y="318">+ GET  /api/toy-graph, /city-graph</text>
    <text x="598" y="333">+ POST /api/run-toy, /api/dispatch</text>
    <text x="598" y="348">+ POST /api/benchmark</text>
    <text x="598" y="363">+ POST /api/run-negative</text>
    <text x="598" y="378">+ sanitize_json(obj) [inf-safe]</text>
  </g>

  <!-- Relationship Connectors -->
  <line x1="580" y1="85" x2="550" y2="85" stroke="#1D4ED8" stroke-width="1.5" marker-end="url(#uml-open)"/>
  <line x1="285" y1="85" x2="315" y2="85" stroke="#334155" stroke-width="1.5" stroke-dasharray="4 3"/>
  <line x1="150" y1="215" x2="150" y2="245" stroke="#334155" stroke-width="1.5" marker-end="url(#uml-arrow)"/>
  <line x1="315" y1="316" x2="340" y2="316" stroke="#334155" stroke-width="1.5" marker-end="url(#uml-arrow)"/>
  <line x1="432" y1="170" x2="260" y2="245" stroke="#0F766E" stroke-width="1.4" stroke-dasharray="4 3" marker-end="url(#uml-open)"/>
  <line x1="705" y1="150" x2="705" y2="245" stroke="#1D4ED8" stroke-width="1.5" marker-end="url(#uml-arrow)"/>
</svg>
""".strip()


def svg_dfd_level1() -> str:
    """Return Level-1 Data Flow Diagram SVG showing end-to-end data stores & processes."""
    return """
<svg viewBox="0 0 840 215" width="100%" xmlns="http://www.w3.org/2000/svg" style="background:#FFFFFF;border:1px solid #94A3B8;border-radius:4px;">
  <defs>
    <marker id="dfd-arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 1 L 9 5 L 0 9 z" fill="#1E293B"/>
    </marker>
  </defs>

  <!-- External Entity: User / Evaluator -->
  <rect x="14" y="72" width="114" height="68" fill="#EFF6FF" stroke="#1E3A8A" stroke-width="1.8"/>
  <text x="71" y="98" font-family="Times New Roman, serif" font-size="11.5" font-weight="700" fill="#1E3A8A" text-anchor="middle">Dispatcher /</text>
  <text x="71" y="114" font-family="Times New Roman, serif" font-size="11.5" font-weight="700" fill="#1E3A8A" text-anchor="middle">Evaluator UI</text>
  <text x="71" y="130" font-family="Consolas, monospace" font-size="8.2" fill="#475569" text-anchor="middle">(Leaflet + Chart.js)</text>

  <!-- Arrows 1.0 <-> User -->
  <line x1="128" y1="92" x2="218" y2="92" stroke="#1E293B" stroke-width="1.5" marker-end="url(#dfd-arr)"/>
  <text x="173" y="85" font-family="Times New Roman, serif" font-size="8.2" fill="#334155" text-anchor="middle">Click (lat,lon), λ</text>
  <line x1="218" y1="122" x2="128" y2="122" stroke="#1E293B" stroke-width="1.5" marker-end="url(#dfd-arr)"/>
  <text x="173" y="136" font-family="Times New Roman, serif" font-size="8.2" fill="#334155" text-anchor="middle">JSON Route + Logs</text>

  <!-- Process 1.0 FastAPI Gateway -->
  <rect x="221" y="64" width="136" height="84" rx="14" fill="#F8FAFC" stroke="#0F766E" stroke-width="1.8"/>
  <text x="289" y="88" font-family="Times New Roman, serif" font-size="11" font-weight="700" fill="#0F766E" text-anchor="middle">1.0 FastAPI REST</text>
  <text x="289" y="104" font-family="Times New Roman, serif" font-size="11" font-weight="700" fill="#0F766E" text-anchor="middle">API Router</text>
  <text x="289" y="122" font-family="Consolas, monospace" font-size="8.5" fill="#475569" text-anchor="middle">/api/dispatch</text>
  <text x="289" y="136" font-family="Consolas, monospace" font-size="8.5" fill="#475569" text-anchor="middle">/api/benchmark</text>

  <!-- Data Store D1: JSON Cache (top middle) -->
  <line x1="400" y1="16" x2="600" y2="16" stroke="#475569" stroke-width="1.5"/>
  <line x1="400" y1="46" x2="600" y2="46" stroke="#475569" stroke-width="1.5"/>
  <line x1="400" y1="16" x2="400" y2="46" stroke="#475569" stroke-width="1.5"/>
  <text x="500" y="35" font-family="Consolas, monospace" font-size="9" font-weight="700" fill="#334155" text-anchor="middle">D1 | city_graph_thiruvananthapuram.json</text>

  <!-- Arrow Process 1 -> Process 2 -->
  <line x1="357" y1="106" x2="425" y2="106" stroke="#1E293B" stroke-width="1.5" marker-end="url(#dfd-arr)"/>
  <text x="391" y="99" font-family="Times New Roman, serif" font-size="8.5" fill="#334155" text-anchor="middle">Incident G</text>

  <!-- Process 2.0 Routing & Dispatch Engine -->
  <rect x="428" y="64" width="164" height="84" rx="14" fill="#FFFBEB" stroke="#B45309" stroke-width="1.8"/>
  <text x="510" y="88" font-family="Times New Roman, serif" font-size="11" font-weight="700" fill="#B45309" text-anchor="middle">2.0 Shortest-Path</text>
  <text x="510" y="104" font-family="Times New Roman, serif" font-size="11" font-weight="700" fill="#B45309" text-anchor="middle">&amp; Dispatch Engine</text>
  <text x="510" y="122" font-family="Times New Roman, serif" font-size="9" fill="#334155" text-anchor="middle">Rev Dijkstra | A* | BF</text>
  <text x="510" y="136" font-family="Times New Roman, serif" font-size="9" fill="#334155" text-anchor="middle">Multi-Criteria Score(h)</text>

  <!-- Arrow D1 -> Process 2 -->
  <line x1="510" y1="46" x2="510" y2="62" stroke="#1E293B" stroke-width="1.5" marker-end="url(#dfd-arr)"/>

  <!-- Arrow Process 2 -> Process 3 -->
  <line x1="592" y1="106" x2="652" y2="106" stroke="#1E293B" stroke-width="1.5" marker-end="url(#dfd-arr)"/>
  <text x="622" y="99" font-family="Times New Roman, serif" font-size="8.5" fill="#334155" text-anchor="middle">Logs</text>

  <!-- Process 3.0 Event Sanitizer & Serializer -->
  <rect x="655" y="64" width="164" height="84" rx="14" fill="#F0FDF4" stroke="#15803D" stroke-width="1.8"/>
  <text x="737" y="88" font-family="Times New Roman, serif" font-size="11" font-weight="700" fill="#15803D" text-anchor="middle">3.0 Telemetry &amp;</text>
  <text x="737" y="104" font-family="Times New Roman, serif" font-size="11" font-weight="700" fill="#15803D" text-anchor="middle">Benchmark Audit</text>
  <text x="737" y="122" font-family="Consolas, monospace" font-size="8.5" fill="#334155" text-anchor="middle">sanitize_json()</text>
  <text x="737" y="136" font-family="Times New Roman, serif" font-size="9" fill="#334155" text-anchor="middle">Cost Equality &amp; Frontiers</text>

  <!-- Data Store D2: Toy / Negative Topologies (bottom) -->
  <line x1="360" y1="170" x2="640" y2="170" stroke="#475569" stroke-width="1.5"/>
  <line x1="360" y1="198" x2="640" y2="198" stroke="#475569" stroke-width="1.5"/>
  <line x1="360" y1="170" x2="360" y2="198" stroke="#475569" stroke-width="1.5"/>
  <text x="500" y="188" font-family="Consolas, monospace" font-size="9" font-weight="700" fill="#334155" text-anchor="middle">D2 | toy_graph &amp; negative_credit/cycle topologies</text>
  <line x1="510" y1="170" x2="510" y2="150" stroke="#1E293B" stroke-width="1.5" marker-end="url(#dfd-arr)"/>
</svg>
""".strip()
