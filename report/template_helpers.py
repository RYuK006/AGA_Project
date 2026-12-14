"""Shared helper utilities and anchor tracking for Providence report generation."""

import base64
import html
import os
from dataclasses import dataclass, field
from typing import Any, Dict, List, Tuple


def file_to_data_uri(path: str) -> str:
    """Read an image file and encode it as a MIME-accurate base64 data URI."""
    ext = os.path.splitext(path)[1].lower()
    mime = "image/jpeg" if ext in (".jpg", ".jpeg") else "image/png"
    with open(path, "rb") as f:
        b64 = base64.b64encode(f.read()).decode("ascii")
    return f"data:{mime};base64,{b64}"


@dataclass
class AnchorRegistry:
    """Tracks ordered TOC chapters/sections, figures, and tables for two-pass paging."""
    toc_items: List[Dict[str, Any]] = field(default_factory=list)
    figures: List[Tuple[str, str]] = field(default_factory=list)
    tables: List[Tuple[str, str]] = field(default_factory=list)

    def add_chapter(self, chapter_num: int, subtitle: str, page_break: bool = True) -> str:
        """Register a centered CHAPTER X + SUBTITLE heading and emit its page anchor."""
        idx = len(self.toc_items)
        self.toc_items.append({
            "idx": idx,
            "label": f"CHAPTER {chapter_num}",
            "title_line2": subtitle.upper(),
            "kind": "chapter",
        })
        pb = '<div class="page-start"></div>\n' if page_break else ""
        return (
            f'{pb}<div style="page-break-inside:avoid;page-break-after:avoid;">\n'
            f'  <div class="marker-anchor">@@TOC:{idx}@@</div>\n'
            f'  <h1 class="chapter-title">CHAPTER {chapter_num}<br>{html.escape(subtitle.upper())}</h1>\n'
            f'</div>'
        )

    def add_references_heading(self) -> str:
        """Register the final unnumbered REFERENCES chapter heading."""
        idx = len(self.toc_items)
        self.toc_items.append({
            "idx": idx,
            "label": "REFERENCES",
            "title_line2": "",
            "kind": "references",
        })
        return (
            f'<div class="page-start"></div>\n'
            f'<div style="page-break-inside:avoid;page-break-after:avoid;">\n'
            f'  <div class="marker-anchor">@@TOC:{idx}@@</div>\n'
            f'  <h1 class="chapter-title">REFERENCES</h1>\n'
            f'</div>'
        )

    def add_section(self, title: str) -> str:
        """Register a numbered subsection (e.g. '1.1 Background') and emit heading HTML."""
        idx = len(self.toc_items)
        self.toc_items.append({
            "idx": idx,
            "label": title,
            "title_line2": "",
            "kind": "section",
        })
        return (
            f'<div style="page-break-inside:avoid;page-break-after:avoid;">\n'
            f'  <div class="marker-anchor">@@TOC:{idx}@@</div>\n'
            f'  <h2 class="sec-title">{html.escape(title)}</h2>\n'
            f'</div>'
        )

    def add_figure(self, fig_num: str, caption: str, inner_html: str) -> str:
        """Register a Figure entry for LIST OF FIGURES and wrap it in an unbreakable figure."""
        idx = len(self.figures)
        self.figures.append((fig_num, caption))
        return (
            f'<figure class="rep-fig">\n'
            f'  <div class="marker-anchor">@@FIG:{idx}@@</div>\n'
            f'  {inner_html}\n'
            f'  <figcaption>{html.escape(fig_num)}: {html.escape(caption)}</figcaption>\n'
            f'</figure>'
        )

    def add_table_caption(self, tbl_num: str, caption: str) -> str:
        """Register a Table entry for LIST OF TABLES and emit a bound table caption."""
        idx = len(self.tables)
        self.tables.append((tbl_num, caption))
        return (
            f'<div class="table-caption">\n'
            f'  <div class="marker-anchor">@@TBL:{idx}@@</div>\n'
            f'  {html.escape(tbl_num)}: {html.escape(caption)}\n'
            f'</div>'
        )
