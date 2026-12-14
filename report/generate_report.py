"""Generate Formal Academic PDF Project Report (A4) for Emergency Ambulance Routing System.

Renders a richly formatted academic HTML document embedding:
- Cover page with team, guide, course, and date metadata
- Clean vector SVG diagrams (from report/diagrams.py)
- Mathematical equations, complexity tables, and algorithm pseudocode
- Complete codebase & REST API architecture audit
- Synchronized pytest logs, 300-query benchmark tables, matplotlib charts, and live UI screenshots
- Outputs A4 PDF via Playwright Chromium: `Emergency_Ambulance_Routing_Report.pdf`
"""

import base64
import html
import json
import os
import sys

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from playwright.sync_api import sync_playwright
from report.sections import (
    build_ch1_problem,
    build_ch2_graph_model,
    build_ch3_algorithms,
    build_ch4_dispatch,
    build_ch5_architecture,
    build_ch6_ui_walkthrough,
    build_ch7_verification_benchmarks,
    build_ch8_conclusion_refs,
    build_cover_and_toc,
)

ASSETS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")
OUTPUT_PDF = os.path.join(ROOT_DIR, "Emergency_Ambulance_Routing_Report.pdf")
HTML_OUT = os.path.join(ASSETS_DIR, "report.html")


def img_to_data_uri(path: str) -> str:
    """Encode PNG asset as base64 data URI for self-contained HTML-to-PDF rendering."""
    with open(path, "rb") as f:
        b64 = base64.b64encode(f.read()).decode("ascii")
    return f"data:image/png;base64,{b64}"


def load_json(name: str) -> dict:
    with open(os.path.join(ASSETS_DIR, name), "r", encoding="utf-8") as f:
        return json.load(f)


def load_text(name: str) -> str:
    with open(os.path.join(ASSETS_DIR, name), "r", encoding="utf-8") as f:
        return f.read()


REPORT_CSS = """
@page {
  size: A4;
  margin: 19mm 15mm 18mm 15mm;
}

* {
  box-sizing: border-box;
}

body {
  font-family: 'Segoe UI', 'Inter', Arial, sans-serif;
  font-size: 9.6pt;
  line-height: 1.45;
  color: #0F172A;
  margin: 0;
  padding: 0;
}

/* Cover Page */
.cover-page {
  page-break-after: always;
  min-height: 248mm;
  max-height: 256mm;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  border: 2px solid #CBD5E1;
  border-top: 8px solid #1D4ED8;
  border-radius: 6px;
  padding: 16mm 14mm;
  background: linear-gradient(180deg, #F8FAFC 0%, #FFFFFF 35%);
}

.cover-kicker {
  font-size: 9.5pt;
  font-weight: 800;
  letter-spacing: 1.2px;
  text-transform: uppercase;
  color: #1D4ED8;
  margin-bottom: 8px;
}

.cover-title {
  font-size: 26pt;
  font-weight: 800;
  line-height: 1.18;
  color: #0F172A;
  margin: 6px 0 12px 0;
}

.cover-subtitle {
  font-size: 12.5pt;
  font-weight: 500;
  color: #475569;
  line-height: 1.45;
  margin-bottom: 18px;
  padding-bottom: 14px;
  border-bottom: 1.5px solid #E2E8F0;
}

.cover-box {
  background: #F8FAFC;
  border: 1px solid #CBD5E1;
  border-left: 4px solid #1D4ED8;
  border-radius: 4px;
  padding: 12px 14px;
  margin: 12px 0;
}

.cover-box-title {
  font-size: 9pt;
  font-weight: 800;
  text-transform: uppercase;
  letter-spacing: 0.8px;
  color: #1E3A8A;
  margin-bottom: 6px;
}

.team-table {
  width: 100%;
  border-collapse: collapse;
  margin-top: 8px;
  font-size: 9.8pt;
}

.team-table th, .team-table td {
  border: 1px solid #CBD5E1;
  padding: 6px 10px;
  text-align: left;
}

.team-table th {
  background: #EFF6FF;
  color: #1E3A8A;
  font-weight: 700;
}

.cover-footer {
  border-top: 1.5px solid #E2E8F0;
  padding-top: 10px;
  display: flex;
  justify-content: space-between;
  gap: 10px;
  font-size: 8.2pt;
  color: #334155;
}

.cover-footer div {
  white-space: nowrap;
}

/* Headings */
h1.chapter-title {
  font-size: 15pt;
  font-weight: 800;
  color: #0F172A;
  border-bottom: 2.5px solid #1D4ED8;
  padding-bottom: 4px;
  margin: 16px 0 9px 0;
  break-inside: avoid;
  page-break-inside: avoid;
  break-after: avoid;
  page-break-after: avoid;
}

.chapter-num {
  color: #1D4ED8;
  font-size: 10pt;
  font-weight: 800;
  text-transform: uppercase;
  letter-spacing: 0.9px;
  display: block;
  margin-bottom: 2px;
}

h2 {
  font-size: 12.2pt;
  font-weight: 700;
  color: #1E3A8A;
  margin: 15px 0 7px 0;
  page-break-after: avoid;
}

h3 {
  font-size: 10.6pt;
  font-weight: 700;
  color: #0F172A;
  margin: 11px 0 5px 0;
  page-break-after: avoid;
}

p {
  margin: 0 0 8px 0;
  text-align: justify;
}

ul, ol {
  margin: 4px 0 10px 0;
  padding-left: 20px;
}

li {
  margin-bottom: 4px;
}

.page-break {
  page-break-before: always;
}

/* Tables */
table.data-table {
  width: 100%;
  border-collapse: collapse;
  margin: 7px 0 11px 0;
  font-size: 8.5pt;
}

table.data-table thead {
  display: table-header-group;
}

table.data-table tr {
  break-inside: avoid;
  page-break-inside: avoid;
}

table.data-table th, table.data-table td {
  border: 1px solid #CBD5E1;
  padding: 5px 7px;
  text-align: left;
  vertical-align: top;
}

table.data-table th {
  background: #F1F5F9;
  color: #0F172A;
  font-weight: 700;
}

table.data-table tr:nth-child(even) td {
  background: #F8FAFC;
}

.mono {
  font-family: 'Consolas', 'JetBrains Mono', monospace;
  font-size: 8.6pt;
}

code {
  font-family: 'Consolas', 'JetBrains Mono', monospace;
  font-size: 8.8pt;
  background: #F1F5F9;
  color: #0F172A;
  padding: 1px 4px;
  border-radius: 3px;
  border: 1px solid #E2E8F0;
}

/* Code / Pseudocode Blocks */
pre.code-block {
  background: #F8FAFC;
  border: 1px solid #CBD5E1;
  border-left: 3.5px solid #334155;
  border-radius: 4px;
  padding: 9px 11px;
  font-family: 'Consolas', 'JetBrains Mono', monospace;
  font-size: 8.2pt;
  line-height: 1.42;
  white-space: pre-wrap;
  word-break: break-word;
  margin: 8px 0 12px 0;
  break-inside: avoid;
}

/* Callouts & Math Boxes */
.callout {
  border-radius: 5px;
  padding: 9px 12px;
  margin: 10px 0 12px 0;
  font-size: 9.4pt;
  break-inside: avoid;
}

.callout-info {
  background: #EFF6FF;
  border: 1px solid #BFDBFE;
  border-left: 4px solid #1D4ED8;
}

.callout-warn {
  background: #FFFBEB;
  border: 1px solid #FDE68A;
  border-left: 4px solid #D97706;
}

.callout-success {
  background: #F0FDF4;
  border: 1px solid #BBF7D0;
  border-left: 4px solid #15803D;
}

.callout-danger {
  background: #FEF2F2;
  border: 1px solid #FECACA;
  border-left: 4px solid #B91C1C;
}

.math-box {
  background: #F8FAFC;
  border: 1px solid #CBD5E1;
  border-radius: 5px;
  padding: 8px 12px;
  margin: 8px 0 12px 0;
  text-align: center;
  font-family: 'Cambria Math', 'Georgia', serif;
  font-size: 10.6pt;
  color: #0F172A;
  break-inside: avoid;
}

/* Figures & Screenshots */
.figure-block {
  margin: 9px 0 11px 0;
  text-align: center;
  break-inside: avoid;
  page-break-inside: avoid;
}

.figure-block img {
  max-width: 100%;
  border: 1px solid #CBD5E1;
  border-radius: 5px;
}

.figure-block img.ui-shot {
  max-height: 92mm;
  width: auto;
  max-width: 100%;
}

.figure-block img.plot-img {
  max-height: 68mm;
  width: auto;
  max-width: 100%;
}

.figure-block svg {
  max-height: 60mm;
  width: 100%;
  height: auto;
}

.figure-caption {
  font-size: 8.7pt;
  font-weight: 600;
  color: #475569;
  margin-top: 5px;
  text-align: center;
}

.kpi-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 8px;
  margin: 10px 0 14px 0;
  break-inside: avoid;
}

.kpi-card {
  background: #F8FAFC;
  border: 1px solid #CBD5E1;
  border-top: 3px solid #1D4ED8;
  border-radius: 5px;
  padding: 8px 9px;
  text-align: center;
}

.kpi-val {
  font-family: 'Consolas', monospace;
  font-size: 13.5pt;
  font-weight: 800;
  color: #0F172A;
}

.kpi-lbl {
  font-size: 7.8pt;
  font-weight: 700;
  text-transform: uppercase;
  color: #475569;
  margin-top: 2px;
}

.toc-list {
  list-style: none;
  padding-left: 0;
  margin: 8px 0;
}

.toc-list li {
  padding: 4px 0;
  border-bottom: 1px dotted #CBD5E1;
  display: flex;
  justify-content: space-between;
  gap: 14px;
  font-size: 9.4pt;
}

.toc-section {
  font-weight: 700;
  color: #0F172A;
}

.toc-sub {
  color: #475569;
  font-size: 9pt;
}

.badge-pass {
  display: inline-block;
  background: #DCFCE7;
  color: #166534;
  border: 1px solid #86EFAC;
  border-radius: 10px;
  padding: 1px 7px;
  font-size: 7.8pt;
  font-weight: 700;
}

.badge-fail {
  display: inline-block;
  background: #FEE2E2;
  color: #991B1B;
  border: 1px solid #FCA5A5;
  border-radius: 10px;
  padding: 1px 7px;
  font-size: 7.8pt;
  font-weight: 700;
}
"""


def build_html_document() -> str:
    """Assemble full A4 HTML document from verified report assets and sections."""
    bench = load_json("report_benchmark_data.json")
    lambda_data = load_json("lambda_sensitivity.json")
    dispatch_snaps = load_json("dispatch_snapshots.json")
    pytest_txt = load_text("pytest_output.txt")

    sections_html = "\n".join([
        build_cover_and_toc(bench, lambda_data),
        build_ch1_problem(),
        build_ch2_graph_model(lambda_data),
        build_ch3_algorithms(),
        build_ch4_dispatch(lambda_data),
        build_ch5_architecture(),
        build_ch6_ui_walkthrough(ASSETS_DIR, dispatch_snaps),
        build_ch7_verification_benchmarks(ASSETS_DIR, pytest_txt, bench),
        build_ch8_conclusion_refs(),
    ])

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8"/>
  <title>Emergency Ambulance Routing System — Project Report</title>
  <style>{REPORT_CSS}</style>
</head>
<body>
{sections_html}
</body>
</html>
"""


def compile_pdf():
    """Compile HTML report to ISO A4 PDF using Playwright headless Chromium."""
    print("[INFO] Assembling HTML report...")
    html_doc = build_html_document()
    with open(HTML_OUT, "w", encoding="utf-8") as f:
        f.write(html_doc)
    print(f"[INFO] Wrote {HTML_OUT}")

    header_tpl = (
        '<div style="width:100%;font-family:Segoe UI,Arial,sans-serif;font-size:7.5pt;'
        'color:#64748B;padding:0 15mm;display:flex;justify-content:space-between;'
        'border-bottom:0.5pt solid #E2E8F0;padding-bottom:3px;">'
        '<span>Emergency Ambulance Routing System</span>'
        '<span>KTU B.Tech S5 • Advanced Graph Algorithms</span>'
        '</div>'
    )
    footer_tpl = (
        '<div style="width:100%;font-family:Segoe UI,Arial,sans-serif;font-size:7.5pt;'
        'color:#64748B;padding:0 15mm;display:flex;justify-content:space-between;'
        'border-top:0.5pt solid #E2E8F0;padding-top:3px;">'
        '<span>Dr. Remya R • PRC24CA001, 020, 039, 049, 055</span>'
        '<span>Page <span class="pageNumber"></span> of <span class="totalPages"></span></span>'
        '</div>'
    )

    print(f"[INFO] Rendering ISO A4 PDF to {OUTPUT_PDF} ...")
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(f"file:///{HTML_OUT.replace(os.sep, '/')}", wait_until="load")
        page.pdf(
            path=OUTPUT_PDF,
            format="A4",
            prefer_css_page_size=True,
            print_background=True,
            display_header_footer=True,
            header_template=header_tpl,
            footer_template=footer_tpl,
            margin={"top": "19mm", "bottom": "18mm", "left": "15mm", "right": "15mm"},
        )
        browser.close()
    print(f"[SUCCESS] Generated A4 PDF: {OUTPUT_PDF}")


if __name__ == "__main__":
    compile_pdf()
