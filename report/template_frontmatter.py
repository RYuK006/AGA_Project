"""Official Providence College of Engineering / KTU PBCAT504 Report Front Matter Builders.

Produces HTML pages matching the visual layout of `PBCST304 PROJECT REPORT TEMPLATE.pdf`:
- Page i (unnumbered): Blue #0070C0 Cover Page with official logo & team roster
- Page ii: Certificate (Providence College of Engineering, Chengannur)
- Page iii: Declaration (with 5-row student signature table)
- Page iv: PBCAT504 Course Outcomes (COs) & CO-PO Mapping Table (from S5 AI Syllabus)
- Page v: Abstract
- Pages vi-vii: Table of Contents (auto-populated dot leaders)
- Pages viii+: List of Figures, List of Tables, List of Abbreviations
"""

import html
import os
from typing import Dict, List, Tuple

from report.template_helpers import file_to_data_uri


TEAM_MEMBERS: List[Tuple[str, str]] = [
    ("Aaron Alex Mathew", "PRC24CA001"),
    ("Anna Alice John", "PRC24CA020"),
    ("Keril Elizabeth Biju", "PRC24CA039"),
    ("Saniya M Philip", "PRC24CA049"),
    ("Subnamol B", "PRC24CA055"),
]

ABBREVIATIONS: List[Tuple[str, str]] = [
    ("AGA", "Advanced Graph Algorithm"),
    ("API", "Application Programming Interface"),
    ("BFS", "Breadth-First Search"),
    ("CORS", "Cross-Origin Resource Sharing"),
    ("CPU", "Central Processing Unit"),
    ("CSS", "Cascading Style Sheets"),
    ("DFD", "Data Flow Diagram"),
    ("DOM", "Document Object Model"),
    ("EMS", "Emergency Medical Services"),
    ("FIFO", "First-In First-Out"),
    ("GIS", "Geographic Information System"),
    ("GPS", "Global Positioning System"),
    ("HTML", "HyperText Markup Language"),
    ("HTTP", "HyperText Transfer Protocol"),
    ("IEEE", "Institute of Electrical and Electronics Engineers"),
    ("ITS", "Intelligent Transportation System"),
    ("JSON", "JavaScript Object Notation"),
    ("KTU", "APJ Abdul Kalam Technological University"),
    ("OSM", "OpenStreetMap"),
    ("PBL", "Project-Based Learning"),
    ("RAM", "Random Access Memory"),
    ("REST", "Representational State Transfer"),
    ("SCC", "Strongly Connected Component"),
    ("SSSP", "Single-Source Shortest Path"),
    ("SVG", "Scalable Vector Graphics"),
    ("UI", "User Interface"),
    ("UML", "Unified Modeling Language"),
]


def load_template_asset_uri(tpl_assets_dir: str, filename: str) -> str:
    """Return base64 data URI for an extracted template asset."""
    return file_to_data_uri(os.path.join(tpl_assets_dir, filename))


COMMON_TEMPLATE_CSS = """
@page {
  size: A4 portrait;
  margin: 26mm 18mm 23mm 18mm;
}
* { box-sizing: border-box; }
html, body {
  margin: 0;
  padding: 0;
  font-family: "Times New Roman", Times, serif;
  font-size: 12pt;
  line-height: 1.55;
  color: #000000;
  background: #FFFFFF;
}
.page-start {
  page-break-before: always;
  break-before: page;
}
h1.chapter-title {
  text-align: center;
  font-size: 14pt;
  font-weight: 700;
  text-transform: uppercase;
  margin: 0 0 14pt 0;
  line-height: 1.5;
  page-break-after: avoid;
}
h2.sec-title {
  font-size: 12pt;
  font-weight: 700;
  margin: 14pt 0 6pt 0;
  text-align: left;
  page-break-after: avoid;
}
h3.subsec-title {
  font-size: 12pt;
  font-weight: 700;
  font-style: italic;
  margin: 10pt 0 4pt 0;
  text-align: left;
  page-break-after: avoid;
}
p {
  margin: 0 0 8pt 0;
  text-align: justify;
}
ul, ol {
  margin: 4pt 0 10pt 0;
  padding-left: 20pt;
}
li {
  margin-bottom: 4pt;
  text-align: justify;
}
.center-text { text-align: center; }

/* Standard Academic Tables */
table.tpl-table {
  width: 100%;
  border-collapse: collapse;
  margin: 10pt 0 12pt 0;
  font-size: 11pt;
  line-height: 1.35;
}
table.tpl-table th, table.tpl-table td {
  border: 0.75pt solid #475569;
  padding: 5pt 6pt;
  vertical-align: middle;
}
table.tpl-table th {
  background: #E2E8F0;
  font-weight: 700;
  text-align: center;
}
table.tpl-table tr {
  page-break-inside: avoid;
  break-inside: avoid;
}
table.tpl-table thead {
  display: table-header-group;
}

/* Template Borderless Gray-Header Tables (LOF, LOT, LOA) */
table.tpl-list-table {
  width: 100%;
  border-collapse: collapse;
  margin: 8pt 0;
  font-size: 10.6pt;
  line-height: 1.28;
}
table.tpl-list-table th {
  background: #D9D9D9;
  font-weight: 700;
  padding: 3.5pt 6pt;
  border: none;
  text-align: left;
}
table.tpl-list-table td {
  padding: 2.5pt 6pt;
  border: none;
  vertical-align: top;
}
table.tpl-list-table th.num, table.tpl-list-table td.num {
  text-align: center;
  width: 82pt;
}
table.tpl-list-table th.col-id, table.tpl-list-table td.col-id {
  width: 92pt;
  text-align: left;
}

/* Table of Contents Dot Leaders */
.toc-row {
  display: flex;
  align-items: baseline;
  margin: 3.5pt 0;
  font-size: 11.5pt;
  line-height: 1.4;
  page-break-inside: avoid;
}
.toc-row.toc-bold {
  font-weight: 700;
  margin-top: 5pt;
}
.toc-row.toc-chap-num {
  page-break-after: avoid;
  break-after: avoid;
}
.toc-row.toc-sub {
  padding-left: 14pt;
  font-weight: 400;
}
.toc-title {
  flex: 0 1 auto;
}
.toc-dots {
  flex: 1 1 auto;
  border-bottom: 1.2pt dotted #000000;
  margin: 0 5pt;
  height: 0.7em;
}
.toc-pg {
  flex: 0 0 auto;
  min-width: 18pt;
  text-align: right;
  font-weight: inherit;
}

/* Signature block on Certificate / Declaration */
.sig-wrap {
  margin-top: 26pt;
  text-align: center;
  page-break-inside: avoid;
}
.sig-name {
  font-weight: 700;
  font-size: 12pt;
}
.sig-line {
  font-size: 11.5pt;
  line-height: 1.4;
}

/* Figures, Equations & Code */
figure.rep-fig {
  margin: 10pt 0 12pt 0;
  text-align: center;
  page-break-inside: avoid;
  break-inside: avoid;
}
figure.rep-fig img {
  max-width: 100%;
  height: auto;
  border: 0.75pt solid #CBD5E1;
}
figcaption {
  margin-top: 5pt;
  font-size: 11pt;
  font-weight: 700;
  text-align: center;
}
.table-caption {
  font-size: 11.5pt;
  font-weight: 700;
  text-align: center;
  margin: 10pt 0 4pt 0;
  page-break-after: avoid;
}
.formula-box {
  background: #F8FAFC;
  border: 0.75pt solid #94A3B8;
  border-left: 3pt solid #1E3A8A;
  padding: 7pt 10pt;
  margin: 8pt 0;
  text-align: center;
  font-size: 11.5pt;
  page-break-inside: avoid;
}
.callout-note {
  background: #F8FAFC;
  border: 0.75pt solid #CBD5E1;
  border-left: 3pt solid #0F766E;
  padding: 7pt 10pt;
  margin: 8pt 0;
  font-size: 11pt;
  page-break-inside: avoid;
}
.req-block {
  margin: 6pt 0 8pt 0;
  page-break-inside: avoid;
}
.req-title {
  font-weight: 700;
  margin-bottom: 2pt;
}
pre.code-block {
  font-family: Consolas, "Courier New", monospace;
  font-size: 7.8pt;
  line-height: 1.28;
  background: #F8FAFC;
  border: 0.75pt solid #CBD5E1;
  padding: 7pt 8pt;
  margin: 6pt 0 10pt 0;
  white-space: pre-wrap;
  word-break: break-word;
  overflow-wrap: anywhere;
}
code {
  font-family: Consolas, "Courier New", monospace;
  font-size: 9.8pt;
  background: #F1F5F9;
  padding: 0.5pt 2.5pt;
  border-radius: 2pt;
}
.keep-together {
  page-break-inside: avoid;
  break-inside: avoid;
}
.marker-anchor {
  display: block;
  height: 1.5pt;
  margin: 0;
  padding: 0;
  font-size: 1pt;
  color: #FFFFFF;
  line-height: 1pt;
}
"""


def build_cover_html(tpl_assets_dir: str) -> str:
    """Return full-bleed #0070C0 ISO A4 Cover Page HTML matching template Page 1."""
    logo_uri = load_template_asset_uri(tpl_assets_dir, "cover_logo.jpg")
    student_rows = "\n".join(
        f'<tr><td class="s-name">{html.escape(name)}</td><td class="s-dash">-</td><td class="s-reg">{html.escape(reg)}</td></tr>'
        for name, reg in TEAM_MEMBERS
    )
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<style>
@page {{
  size: A4 portrait;
  margin: 0;
}}
html, body {{
  margin: 0;
  padding: 0;
  width: 210mm;
  height: 297mm;
  background: #0070C0;
  color: #000000;
  font-family: "Times New Roman", Times, serif;
}}
.cover-sheet {{
  width: 210mm;
  height: 297mm;
  padding: 23mm 16mm 14mm 16mm;
  box-sizing: border-box;
  text-align: center;
  display: flex;
  flex-direction: column;
  align-items: center;
}}
.c-title {{
  font-size: 15pt;
  font-weight: 700;
  letter-spacing: 0.3pt;
  margin-bottom: 14mm;
  text-transform: uppercase;
}}
.c-report {{
  font-size: 12.5pt;
  font-weight: 700;
  margin-bottom: 2.5mm;
}}
.c-submitted {{
  font-size: 11.5pt;
  margin-bottom: 6mm;
}}
table.c-roster {{
  margin: 0 auto 10mm auto;
  border-collapse: collapse;
  font-size: 12pt;
  font-weight: 700;
}}
table.c-roster td {{
  padding: 1.4mm 3mm;
}}
td.s-name {{
  text-align: left;
  min-width: 54mm;
}}
td.s-dash {{
  text-align: center;
  width: 10mm;
}}
td.s-reg {{
  text-align: left;
  min-width: 30mm;
}}
.c-guided {{
  font-size: 12pt;
  margin-bottom: 3.5mm;
}}
.c-guide-name {{
  font-size: 12.5pt;
  font-weight: 700;
  margin-bottom: 10mm;
}}
.c-to {{
  font-size: 12pt;
  margin-bottom: 7mm;
}}
.c-italic {{
  font-style: italic;
  font-size: 12pt;
  line-height: 1.65;
}}
.c-course {{
  font-size: 12pt;
  font-weight: 700;
  line-height: 1.65;
}}
.c-logo-box {{
  margin: 5mm auto 5mm auto;
  background: #FFFFFF;
  padding: 1mm;
  display: inline-block;
}}
.c-logo-box img {{
  width: 45mm;
  height: auto;
  display: block;
}}
.c-dept {{
  font-size: 11pt;
  margin-top: 2mm;
  margin-bottom: 2mm;
  text-transform: uppercase;
}}
.c-college {{
  font-size: 14pt;
  font-weight: 700;
  margin-bottom: 4.5mm;
  text-transform: uppercase;
}}
.c-date {{
  font-size: 14pt;
  font-weight: 700;
  text-transform: uppercase;
}}
</style>
</head>
<body>
  <div class="cover-sheet">
    <div class="c-title">EMERGENCY AMBULANCE ROUTING SYSTEM</div>

    <div class="c-report">PROJECT REPORT</div>
    <div class="c-submitted">SUBMITTED BY</div>

    <table class="c-roster">
      {student_rows}
    </table>

    <div class="c-guided">Guided by</div>
    <div class="c-guide-name">Dr. Remya R</div>

    <div class="c-to">To</div>

    <div class="c-italic">APJ Abdul Kalam Technological University</div>
    <div class="c-italic">in partial fulfillment of the requirements for the course</div>
    <div class="c-course">PBCAT504 &ndash; ADVANCED GRAPH ALGORITHM</div>
    <div class="c-italic">in</div>
    <div class="c-italic">Computer Science and Engineering (Artificial Intelligence)</div>

    <div class="c-logo-box">
      <img src="{logo_uri}" alt="Providence College of Engineering Logo" />
    </div>

    <div class="c-dept">DEPARTMENT OF COMPUTER SCIENCE AND ENGINEERING (ARTIFICIAL INTELLIGENCE)</div>
    <div class="c-college">PROVIDENCE COLLEGE OF ENGINEERING, CHENGANNUR</div>
    <div class="c-date">OCTOBER 2026</div>
  </div>
</body>
</html>"""


def build_frontmatter_html(
    tpl_assets_dir: str,
    toc_entries: List[Dict[str, str]],
    lof_entries: List[Tuple[str, str, str]],
    lot_entries: List[Tuple[str, str, str]],
    front_pages: Dict[str, str],
) -> str:
    """Return HTML for Roman-numeral front matter pages (Certificate -> Abbreviations)."""
    seal_uri = load_template_asset_uri(tpl_assets_dir, "cert_seal.jpg")

    cert_roster = "\n".join(
        f'<tr><td style="text-align:left;min-width:52mm;padding:2pt 4pt;">{html.escape(n)}</td>'
        f'<td style="text-align:center;width:12mm;">-</td>'
        f'<td style="text-align:left;padding:2pt 4pt;">{html.escape(r)}</td></tr>'
        for n, r in TEAM_MEMBERS
    )

    decl_rows = "\n".join(
        f'<tr><td style="text-align:center;">{idx}</td>'
        f'<td>{html.escape(n)}</td>'
        f'<td style="text-align:center;">{html.escape(r)}</td>'
        f'<td style="min-width:34mm;">&nbsp;</td></tr>'
        for idx, (n, r) in enumerate(TEAM_MEMBERS, start=1)
    )

    co_rows = [
        ("CO1", "Explain fundamental graph concepts and algorithms to analyse and solve problems involving paths, cycles, trees, and network optimization.", "K3"),
        ("CO2", "Illustrate matching and covering problems in graphs using algorithms and theorems, including Hall's Condition, the Min-Max Theorem, and the Hungarian Algorithm.", "K3"),
        ("CO3", "Apply connectivity and paths including Network Flow Ford-Fulkerson Labeling Algorithm, Max-Flow Min-cut Theorem, Menger's Proof using Max-Flow Min-Cut Theorem.", "K3"),
        ("CO4", "Illustrate Vertex Coloring and Upper Bounds, Brooks’ Theorem and Color-Critical Graphs, Counting Proper Colorings.", "K3"),
        ("CO5", "Apply concepts of planar graphs, including Kuratowski's and Wagner's theorems, to analyze graph planarity and edge-coloring, while solving complex problems related to Hamiltonian graphs, the Traveling Salesman Problem, and dominating sets.", "K3"),
    ]
    co_html = "\n".join(
        f'<tr><td style="text-align:center;font-weight:700;width:44pt;">{co}</td>'
        f'<td style="text-align:left;">{html.escape(desc)}</td>'
        f'<td style="text-align:center;font-weight:700;width:62pt;">{kl}</td></tr>'
        for co, desc, kl in co_rows
    )

    po_headers = "".join(f"<th>PO{i}</th>" for i in range(1, 13))
    copo_rows = "\n".join(
        f"<tr><td style='text-align:center;font-weight:700;'>CO{c}</td>"
        + "".join(
            f"<td style='text-align:center;'>{'3' if p in (1, 2, 3, 12) else ''}</td>"
            for p in range(1, 13)
        )
        + "</tr>"
        for c in range(1, 6)
    )

    # TOC items: fixed Roman front matter entries + dynamic body TOC entries
    front_toc = [
        {"title": "ABSTRACT", "pg": front_pages.get("ABSTRACT", "v"), "style": "toc-bold"},
        {"title": "LIST OF FIGURES", "pg": front_pages.get("LIST OF FIGURES", "viii"), "style": "toc-bold"},
        {"title": "LIST OF TABLES", "pg": front_pages.get("LIST OF TABLES", "ix"), "style": "toc-bold"},
        {"title": "LIST OF ABBREVIATIONS", "pg": front_pages.get("LIST OF ABBREVIATIONS", "x"), "style": "toc-bold"},
    ]
    all_toc = front_toc + toc_entries
    toc_html_parts = []
    for item in all_toc:
        cls = item.get("style", "")
        toc_html_parts.append(
            f'<div class="toc-row {cls}">'
            f'<span class="toc-title">{html.escape(item["title"])}</span>'
            f'<span class="toc-dots"></span>'
            f'<span class="toc-pg">{html.escape(str(item["pg"]))}</span>'
            f'</div>'
        )
    toc_html = "\n".join(toc_html_parts)

    lof_html = "\n".join(
        f'<tr><td class="col-id">{html.escape(fnum)}</td>'
        f'<td>{html.escape(fname)}</td>'
        f'<td class="num">{html.escape(str(fpg))}</td></tr>'
        for fnum, fname, fpg in lof_entries
    )

    lot_html = "\n".join(
        f'<tr><td class="col-id">{html.escape(tnum)}</td>'
        f'<td>{html.escape(tname)}</td>'
        f'<td class="num">{html.escape(str(tpg))}</td></tr>'
        for tnum, tname, tpg in lot_entries
    )

    loa_html = "\n".join(
        f'<tr><td style="width:115pt;font-weight:700;">{html.escape(abbr)}</td>'
        f'<td>{html.escape(exp)}</td></tr>'
        for abbr, exp in ABBREVIATIONS
    )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<style>
{COMMON_TEMPLATE_CSS}
.cert-dept {{
  text-align: center;
  font-size: 12pt;
  text-transform: uppercase;
  margin-top: 2pt;
}}
.cert-college {{
  text-align: center;
  font-size: 13.5pt;
  font-weight: 700;
  text-transform: uppercase;
  margin-bottom: 8pt;
}}
.cert-seal {{
  display: block;
  margin: 8pt auto 12pt auto;
  width: 36mm;
  height: auto;
}}
</style>
</head>
<body>

<!-- PAGE ii: CERTIFICATE -->
<div class="cert-dept">DEPARTMENT OF COMPUTER SCIENCE AND ENGINEERING (ARTIFICIAL INTELLIGENCE)</div>
<div class="cert-college">PROVIDENCE COLLEGE OF ENGINEERING, CHENGANNUR</div>
<img class="cert-seal" src="{seal_uri}" alt="Providence College Seal" />
<h1 class="chapter-title" style="margin-bottom:14pt;">CERTIFICATE</h1>

<p>
  Certified that the report entitled &lsquo;<strong>EMERGENCY AMBULANCE ROUTING SYSTEM</strong>&rsquo; is the report of the project completed under our guidance by the following students of Fifth Semester, B.Tech Degree in Computer Science &amp; Engineering (Artificial Intelligence) during the academic year <strong>2026&ndash;2027</strong> in partial fulfillment of the requirements for the course <strong>PBCAT504 &ndash; ADVANCED GRAPH ALGORITHM</strong>, prescribed by APJ Abdul Kalam Technological University, Kerala.
</p>

<table style="margin:14pt auto 16pt auto;border-collapse:collapse;font-size:12pt;font-weight:700;">
  {cert_roster}
</table>

<div class="sig-wrap">
  <div class="sig-name">Dr. Remya R</div>
  <div class="sig-line">Project Guide &amp; Head of the Department</div>
  <div class="sig-line">Dept. of Computer Science &amp; Engineering (Artificial Intelligence)</div>
  <div class="sig-line">Providence College of Engineering</div>
  <div class="sig-line">Chengannur</div>
</div>

<!-- PAGE iii: DECLARATION -->
<div class="page-start"></div>
<h1 class="chapter-title">DECLARATION</h1>

<p>
  We, hereby declare that, this project report entitled &lsquo;<strong>EMERGENCY AMBULANCE ROUTING SYSTEM</strong>&rsquo; submitted for the partial fulfilment of the requirements for the course <strong>PBCAT504 &ndash; Advanced Graph Algorithm</strong>, prescribed by APJ Abdul Kalam Technological University, Kerala, is the bonafide work of ours carried out under the supervision of <strong>Dr. Remya R, Head of the Department, Department of Computer Science and Engineering (Artificial Intelligence)</strong>. We declare that, to the best of our knowledge, the work reported herein does not form part of any other project report or dissertation on the basis of which a degree or award was conferred on an earlier occasion to any other candidate. The content of this report is not being presented by any other student to this or any other University for the award of a degree.
</p>

<table class="tpl-table" style="margin-top:12pt;">
  <thead>
    <tr>
      <th style="width:36pt;">Sl. No.</th>
      <th>Name of Student</th>
      <th style="width:92pt;">Register Number</th>
      <th style="width:110pt;">Signature</th>
    </tr>
  </thead>
  <tbody>
    {decl_rows}
  </tbody>
</table>

<div class="sig-wrap" style="margin-top:18pt;">
  <div class="sig-name">Dr. Remya R</div>
  <div class="sig-line">Project Guide &amp; Head of the Department</div>
  <div class="sig-line">Dept. of Computer Science &amp; Engineering (Artificial Intelligence)</div>
  <div class="sig-line">Providence College of Engineering</div>
  <div class="sig-line">Chengannur</div>
</div>
<div style="text-align:right;margin-top:18pt;font-size:12pt;">Date: 31/10/2026</div>

<!-- PAGE iv: COURSE OUTCOMES & CO-PO MAPPING -->
<div class="page-start"></div>
<div style="font-size:12.5pt;font-weight:700;text-align:center;margin-bottom:8pt;">PBCAT504 ADVANCED GRAPH ALGORITHM</div>
<div style="font-size:11.5pt;font-weight:700;margin-bottom:4pt;">COURSE OUTCOMES (COs)</div>
<p style="margin-bottom:4pt;font-size:11pt;">At the end of the course students should be able to:</p>

<table class="tpl-table" style="font-size:10pt;margin-top:4pt;">
  <thead>
    <tr>
      <th style="width:44pt;">CO</th>
      <th>Course Outcome</th>
      <th style="width:66pt;">Bloom&rsquo;s Knowledge Level (KL)</th>
    </tr>
  </thead>
  <tbody>
    {co_html}
  </tbody>
</table>
<div style="font-style:italic;font-size:9.8pt;margin-bottom:10pt;">
  Note: K1- Remember, K2- Understand, K3- Apply, K4- Analyse, K5- Evaluate, K6- Create
</div>

<div style="font-size:11.5pt;font-weight:700;margin-bottom:4pt;">CO-PO Mapping Table:</div>
<table class="tpl-table" style="font-size:9.8pt;margin-top:4pt;">
  <thead>
    <tr>
      <th></th>
      {po_headers}
    </tr>
  </thead>
  <tbody>
    {copo_rows}
  </tbody>
</table>
<div style="font-style:italic;font-size:9.8pt;margin-bottom:10pt;">
  Note: 1: Slight (Low), 2: Moderate (Medium), 3: Substantial (High), -: No Correlation
</div>
<div class="callout-note" style="font-size:10pt;">
  <strong>Project Syllabus Alignment (PBCAT504, Project-Based Learning &mdash; 30 CIE Marks):</strong> This implementation directly operationalizes <strong>CO1</strong> (paths, directed cycles, negative-weight cycle detection, and shortest-path network optimization) and <strong>CO3</strong> (graph connectivity and Strongly Connected Component extraction via Tarjan&rsquo;s DFS algorithm) in an interactive emergency ambulance routing domain.
</div>

<!-- PAGE v: ABSTRACT -->
<div class="page-start"></div>
<span class="marker-anchor">@@FM_MARK:ABSTRACT@@</span>
<h1 class="chapter-title">ABSTRACT</h1>
<p>
  In time-critical medical emergencies, every delayed second increases clinical morbidity and mortality. An Emergency Medical Services (EMS) dispatcher must resolve three tightly coupled graph-algorithmic decisions upon receiving an emergency call: identifying the ambulance that can reach the incident scene earliest across a directed one-way and two-way road network, selecting the optimal receiving hospital considering both transit delay and emergency ward availability, and computing minimum-time routes rather than naive Euclidean or shortest-distance paths. The <strong>Emergency Ambulance Routing System</strong> fulfills the KTU B.Tech S5 <em>PBCAT504 &ndash; Advanced Graph Algorithm</em> curriculum by implementing Dijkstra&rsquo;s algorithm (<code>heapq</code>, O((V+E) log V)), A* search with an admissible spatial heuristic (<em>f = g + h</em>), and the Bellman-Ford algorithm ((V&minus;1) relaxation passes plus V-th verification pass, O(VE)) strictly from scratch in pure Python.
</p>
<p>
  To ensure total pairwise reachability, road topologies are extracted to their largest Strongly Connected Component (SCC) via Tarjan&rsquo;s algorithm, yielding a verified 238-intersection, 699-directed-edge benchmark network in offline fallback mode. A single Dijkstra traversal on the reversed graph ranks all K&nbsp;=&nbsp;8 synthetic ambulances simultaneously, while A* evaluates candidate hospitals under the tunable multi-criteria score <code>score(h) = travel_time(h) + &lambda; &middot; unavailability_penalty(h)</code>. Empirical verification confirms 6/6 passing <code>pytest</code> checks, 100.0% path-cost equality across N&nbsp;=&nbsp;300 randomized queries, a 2.01&times; reduction in node expansions by A* (59.897 vs. 120.107 mean nodes), honest disclosure of Bellman-Ford&rsquo;s 15.8&times; O(VE) runtime overhead (N&nbsp;=&nbsp;25), and interactive visual proof of why Dijkstra fails while Bellman-Ford succeeds under negative-credit signal preemption and negative-weight cycles.
</p>

<!-- PAGES vi-vii: TABLE OF CONTENTS -->
<div class="page-start"></div>
<h1 class="chapter-title">TABLE OF CONTENTS</h1>
{toc_html}

<!-- LIST OF FIGURES -->
<div class="page-start"></div>
<span class="marker-anchor">@@FM_MARK:LIST OF FIGURES@@</span>
<h1 class="chapter-title">LIST OF FIGURES</h1>
<table class="tpl-list-table">
  <thead>
    <tr>
      <th class="col-id">Figure number</th>
      <th>Figure Name</th>
      <th class="num">Page Number</th>
    </tr>
  </thead>
  <tbody>
    {lof_html}
  </tbody>
</table>

<!-- LIST OF TABLES -->
<div class="page-start"></div>
<span class="marker-anchor">@@FM_MARK:LIST OF TABLES@@</span>
<h1 class="chapter-title">LIST OF TABLES</h1>
<table class="tpl-list-table">
  <thead>
    <tr>
      <th class="col-id">Table Number</th>
      <th>Table Name</th>
      <th class="num">Page Number</th>
    </tr>
  </thead>
  <tbody>
    {lot_html}
  </tbody>
</table>

<!-- LIST OF ABBREVIATIONS -->
<div class="page-start"></div>
<span class="marker-anchor">@@FM_MARK:LIST OF ABBREVIATIONS@@</span>
<h1 class="chapter-title">LIST OF ABBREVIATIONS</h1>
<table class="tpl-list-table">
  <thead>
    <tr>
      <th style="width:115pt;">Abbreviation</th>
      <th>Expansion</th>
    </tr>
  </thead>
  <tbody>
    {loa_html}
  </tbody>
</table>

</body>
</html>"""
