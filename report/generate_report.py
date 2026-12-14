"""Two-Pass ISO A4 Report Compiler matching Providence / KTU PBCAT504 Template.

Stages:
1. Renders Cover Page (`cover.html` -> `cover_tmp.pdf`, full-bleed #0070C0).
2. Renders Body + References (`body.html` -> `body_tmp.pdf`), extracting exact Arabic
   page numbers for every Chapter, Section, Figure, and Table via embedded markers.
3. Renders Front Matter in two convergence passes (`front.html` -> `front_tmp.pdf`),
   computing exact lowercase Roman page numbers (`ii`, `iii`, ...) and dot-leader TOC.
4. Stamps the official Providence crest header, crimson-gold footer bar, and centered
   Times New Roman Roman/Arabic page numbers across all interior pages via PyMuPDF.
5. Outputs final compiled A4 PDF to `Emergency_Ambulance_Routing_Report.pdf`.
"""

import json
import os
import re
import sys
from typing import Dict, List, Tuple

import fitz
from playwright.sync_api import sync_playwright

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from report.template_chapters import (
    build_ch1_introduction,
    build_ch2_objectives,
    build_ch3_system_analysis,
    build_ch4_system_design,
    build_ch5_storage_design,
    build_ch6_implementation,
)
from report.template_frontmatter import (
    COMMON_TEMPLATE_CSS,
    build_cover_html,
    build_frontmatter_html,
)
from report.template_helpers import AnchorRegistry
from report.template_results_code import (
    build_ch7_results,
    build_ch8_code_listing,
    build_ch9_and_references,
)

REPORT_DIR = os.path.dirname(os.path.abspath(__file__))
ASSETS_DIR = os.path.join(REPORT_DIR, "assets")
TPL_ASSETS_DIR = os.path.join(REPORT_DIR, "template_assets")
OUTPUT_PDF = os.path.join(ROOT_DIR, "Emergency_Ambulance_Routing_Report.pdf")


def to_roman(num: int) -> str:
    """Convert positive integer to lowercase Roman numeral string."""
    val = [1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1]
    syb = ["m", "cm", "d", "cd", "c", "xc", "l", "xl", "x", "ix", "v", "iv", "i"]
    out = []
    n = max(1, num)
    for v, s in zip(val, syb):
        while n >= v:
            out.append(s)
            n -= v
    return "".join(out)


def _load_json(name: str) -> dict:
    with open(os.path.join(ASSETS_DIR, name), "r", encoding="utf-8") as f:
        return json.load(f)


def _load_text(name: str) -> str:
    with open(os.path.join(ASSETS_DIR, name), "r", encoding="utf-8") as f:
        return f.read()


def _render_html_to_pdf(page, html_path: str, pdf_path: str, cover_mode: bool = False):
    """Print an HTML file to A4 PDF using Playwright headless Chromium."""
    page.goto(f"file:///{html_path.replace(os.sep, '/')}", wait_until="load")
    margin = {"top": "0mm", "right": "0mm", "bottom": "0mm", "left": "0mm"} if cover_mode else {
        "top": "26mm", "right": "18mm", "bottom": "23mm", "left": "18mm"
    }
    page.pdf(
        path=pdf_path,
        format="A4",
        prefer_css_page_size=True,
        print_background=True,
        display_header_footer=False,
        margin=margin,
    )


def _extract_body_anchors(body_pdf_path: str) -> Tuple[Dict[int, str], Dict[int, str], Dict[int, str]]:
    """Scan rendered body PDF pages for TOC, FIG, and TBL page markers."""
    doc = fitz.open(body_pdf_path)
    toc_pages: Dict[int, str] = {}
    fig_pages: Dict[int, str] = {}
    tbl_pages: Dict[int, str] = {}

    for pno in range(len(doc)):
        txt = doc[pno].get_text("text")
        pg_str = str(pno + 1)
        for m in re.finditer(r"@@TOC:(\d+)@@", txt):
            toc_pages.setdefault(int(m.group(1)), pg_str)
        for m in re.finditer(r"@@FIG:(\d+)@@", txt):
            fig_pages.setdefault(int(m.group(1)), pg_str)
        for m in re.finditer(r"@@TBL:(\d+)@@", txt):
            tbl_pages.setdefault(int(m.group(1)), pg_str)

    doc.close()
    return toc_pages, fig_pages, tbl_pages


def _extract_front_marks(front_pdf_path: str) -> Dict[str, str]:
    """Scan rendered frontmatter PDF pages and return Roman numerals (starting at ii)."""
    doc = fitz.open(front_pdf_path)
    marks: Dict[str, str] = {}
    for pno in range(len(doc)):
        txt = doc[pno].get_text("text")
        pg_roman = to_roman(pno + 2)
        for m in re.finditer(r"@@FM_MARK:([^@]+)@@", txt):
            marks.setdefault(m.group(1).strip(), pg_roman)
    doc.close()
    return marks


def _stamp_template_chrome(doc: fitz.Document, start_num: int, is_roman: bool):
    """Stamp official Providence top-right crest, crimson-gold footer bar, and page numbers."""
    with open(os.path.join(TPL_ASSETS_DIR, "header_logo.jpg"), "rb") as f:
        header_bytes = f.read()
    with open(os.path.join(TPL_ASSETS_DIR, "footer_bar.jpg"), "rb") as f:
        footer_bytes = f.read()

    # Exact coordinates aligned with PBCST304 PROJECT REPORT TEMPLATE.pdf A4 geometry
    header_rect = fitz.Rect(336.5, 12.75, 541.6, 69.0)
    footer_rect = fitz.Rect(0.0, 818.25, 595.28, 841.89)
    num_rect = fitz.Rect(0.0, 783.0, 595.28, 804.0)

    for idx in range(len(doc)):
        page = doc[idx]
        page.insert_image(header_rect, stream=header_bytes, keep_proportion=True)
        page.insert_image(footer_rect, stream=footer_bytes, keep_proportion=False)
        label = to_roman(start_num + idx) if is_roman else str(start_num + idx)
        page.insert_textbox(
            num_rect,
            label,
            fontsize=11.5,
            fontname="tiro",
            color=(0.0, 0.0, 0.0),
            align=fitz.TEXT_ALIGN_CENTER,
        )


def build_body_html(reg: AnchorRegistry) -> str:
    """Assemble Chapters 1 through 9 + References HTML string."""
    bench_data = _load_json("report_benchmark_data.json")
    sens_data = _load_json("lambda_sensitivity.json")
    pytest_txt = _load_text("pytest_output.txt")

    body_chunks = [
        build_ch1_introduction(reg),
        build_ch2_objectives(reg),
        build_ch3_system_analysis(reg),
        build_ch4_system_design(reg),
        build_ch5_storage_design(reg, sens_data),
        build_ch6_implementation(reg),
        build_ch7_results(reg, ASSETS_DIR, pytest_txt, bench_data, sens_data),
        build_ch8_code_listing(reg, ROOT_DIR),
        build_ch9_and_references(reg),
    ]
    joined = "\n".join(body_chunks)

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<style>
{COMMON_TEMPLATE_CSS}
</style>
</head>
<body>
{joined}
</body>
</html>"""


def _build_toc_lof_lot(
    reg: AnchorRegistry,
    toc_pages: Dict[int, str],
    fig_pages: Dict[int, str],
    tbl_pages: Dict[int, str],
):
    """Build ordered TOC, LOF, and LOT tables from parsed PDF page mappings."""
    toc_entries = []
    for item in reg.toc_items:
        pg = toc_pages.get(item["idx"], "?")
        if item["kind"] == "chapter":
            toc_entries.append({"title": item["label"], "pg": pg, "style": "toc-bold toc-chap-num"})
            toc_entries.append({"title": item["title_line2"], "pg": pg, "style": "toc-bold"})
        elif item["kind"] == "references":
            toc_entries.append({"title": item["label"], "pg": pg, "style": "toc-bold"})
        else:
            toc_entries.append({"title": item["label"], "pg": pg, "style": "toc-sub"})

    lof_entries = [
        (fnum, fname, fig_pages.get(i, "?"))
        for i, (fnum, fname) in enumerate(reg.figures)
    ]
    lot_entries = [
        (tnum, tname, tbl_pages.get(i, "?"))
        for i, (tnum, tname) in enumerate(reg.tables)
    ]
    return toc_entries, lof_entries, lot_entries


def compile_pdf():
    """Compile official two-pass ISO A4 Providence template report."""
    os.makedirs(ASSETS_DIR, exist_ok=True)
    reg = AnchorRegistry()

    cover_html_path = os.path.join(ASSETS_DIR, "cover.html")
    front_html_path = os.path.join(ASSETS_DIR, "frontmatter.html")
    body_html_path = os.path.join(ASSETS_DIR, "body.html")

    cover_tmp = os.path.join(ASSETS_DIR, "cover_tmp.pdf")
    front_tmp = os.path.join(ASSETS_DIR, "front_tmp.pdf")
    body_tmp = os.path.join(ASSETS_DIR, "body_tmp.pdf")

    try:
        print("[INFO] Assembling Cover and Chapters 1-9 HTML...")
        with open(cover_html_path, "w", encoding="utf-8") as f:
            f.write(build_cover_html(TPL_ASSETS_DIR))
        with open(body_html_path, "w", encoding="utf-8") as f:
            f.write(build_body_html(reg))

        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            page = browser.new_page()

            print("[INFO] Pass 1: Rendering Cover & Body PDF to compute exact pagination...")
            _render_html_to_pdf(page, cover_html_path, cover_tmp, cover_mode=True)
            _render_html_to_pdf(page, body_html_path, body_tmp, cover_mode=False)

            toc_pages, fig_pages, tbl_pages = _extract_body_anchors(body_tmp)
            if len(toc_pages) != len(reg.toc_items):
                print(f"[WARN] TOC anchors matched {len(toc_pages)}/{len(reg.toc_items)}")
            if len(fig_pages) != len(reg.figures):
                print(f"[WARN] FIG anchors matched {len(fig_pages)}/{len(reg.figures)}")
            if len(tbl_pages) != len(reg.tables):
                print(f"[WARN] TBL anchors matched {len(tbl_pages)}/{len(reg.tables)}")

            toc_entries, lof_entries, lot_entries = _build_toc_lof_lot(
                reg, toc_pages, fig_pages, tbl_pages
            )

            print("[INFO] Pass 2: Resolving Roman front-matter pagination & dot-leader TOC...")
            front_pages: Dict[str, str] = {}
            for _ in range(3):
                with open(front_html_path, "w", encoding="utf-8") as f:
                    f.write(
                        build_frontmatter_html(
                            TPL_ASSETS_DIR, toc_entries, lof_entries, lot_entries, front_pages
                        )
                    )
                _render_html_to_pdf(page, front_html_path, front_tmp, cover_mode=False)
                new_marks = _extract_front_marks(front_tmp)
                if new_marks == front_pages:
                    break
                front_pages = new_marks

            browser.close()

        print("[INFO] Stamping official Providence crest header, footer bar & page numbers...")
        cover_doc = fitz.open(cover_tmp)
        front_doc = fitz.open(front_tmp)
        body_doc = fitz.open(body_tmp)

        _stamp_template_chrome(front_doc, start_num=2, is_roman=True)
        _stamp_template_chrome(body_doc, start_num=1, is_roman=False)

        final_doc = fitz.open()
        final_doc.insert_pdf(cover_doc)
        final_doc.insert_pdf(front_doc)
        final_doc.insert_pdf(body_doc)
        final_doc.save(OUTPUT_PDF, deflate=True, garbage=4)

        total_pages = len(final_doc)
        front_count = len(front_doc)
        body_count = len(body_doc)

        cover_doc.close()
        front_doc.close()
        body_doc.close()
        final_doc.close()

        print(
            f"[SUCCESS] Generated Providence PBCAT504 ISO A4 PDF: {OUTPUT_PDF} "
            f"(Total={total_pages} pages: 1 cover + {front_count} Roman [ii..{to_roman(front_count + 1)}] "
            f"+ {body_count} Arabic [1..{body_count}])"
        )
    finally:
        for tmp_path in (cover_tmp, front_tmp, body_tmp):
            if os.path.exists(tmp_path):
                try:
                    os.remove(tmp_path)
                except OSError:
                    pass


if __name__ == "__main__":
    compile_pdf()
