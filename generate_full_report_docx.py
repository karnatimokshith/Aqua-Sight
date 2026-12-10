"""
Orchestrates the generation of AquaSight_Full_Project_Report.docx
following the exact structure of the 7-chapter + 6-appendix template.
Supports reading optional page_map.json for exact TOC / LOF / LOT page numbers.
"""

import os
import json
from docx import Document
from report_builder_helpers import configure_page_margins, clear_header_footer
from report_sections_p1 import build_front_matter, build_chapters_1_to_4
from report_sections_p2 import build_chapters_5_to_appendices

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FIG_DIR = os.path.join(BASE_DIR, "report_figures")
PAGE_MAP_FILE = os.path.join(BASE_DIR, "report_page_map.json")
OUT_DOCX = os.path.join(BASE_DIR, "AquaSight_Full_Project_Report_Final.docx")


def build_report():
    page_map = {}
    if os.path.exists(PAGE_MAP_FILE):
        with open(PAGE_MAP_FILE, "r", encoding="utf-8") as f:
            page_map = json.load(f)

    doc = Document()
    style = doc.styles['Normal']
    style.font.name = 'Times New Roman'

    # Configure Front Matter section (pages 1–10: borders, no header/footer)
    sec0 = doc.sections[0]
    configure_page_margins(sec0)
    clear_header_footer(sec0)

    build_front_matter(doc, page_map)
    build_chapters_1_to_4(doc, FIG_DIR)
    build_chapters_5_to_appendices(doc, FIG_DIR)

    doc.save(OUT_DOCX)
    print(f"[SUCCESS] Saved project report DOCX: {OUT_DOCX}")


if __name__ == "__main__":
    build_report()
