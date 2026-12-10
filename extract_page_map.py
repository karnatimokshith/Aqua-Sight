"""
Parses AquaSight_Full_Project_Report.pdf via pypdf to extract the exact
printed page number (`Dept of CST <N>`) for every Chapter, Section, Figure,
Table, References, and Appendix, saving report_page_map.json.
"""

import re
import json
from pypdf import PdfReader

reader = PdfReader("AquaSight_Full_Project_Report.pdf")
print(f"Total PDF pages: {len(reader.pages)}")

# Find the page where CHAPTER 1 starts (after front matter, has running header)
ch1_pdf_idx = None
for idx, page in enumerate(reader.pages):
    txt = page.extract_text() or ""
    if "AQUA-SIGHT: RIVER WATER QUALITY" in txt and "CHAPTER 1" in txt:
        ch1_pdf_idx = idx
        break

print(f"CHAPTER 1 starts at 0-based PDF index: {ch1_pdf_idx} (Printed page 1)")
page_map = {}

for idx, page in enumerate(reader.pages):
    txt = page.extract_text() or ""
    lines = [l.strip() for l in txt.splitlines() if l.strip()]

    # Capture Table A.1 on Front Matter
    if idx < ch1_pdf_idx:
        if any(l.startswith("Table A.1.") for l in lines):
            page_map["Table A.1"] = idx + 1
        continue

    # Printed body page number (Chapter 1 starts at 1)
    # Check footer "Dept of CST X" or compute (idx - ch1_pdf_idx + 1)
    printed_pg = idx - ch1_pdf_idx + 1
    m_foot = re.search(r"Dept of CST\s+(\d+)", txt)
    if m_foot:
        printed_pg = int(m_foot.group(1))

    for ln in lines:
        m_ch = re.match(r"^CHAPTER (\d+)\b", ln)
        if m_ch:
            page_map[f"CHAPTER {m_ch.group(1)}"] = printed_pg
            page_map[f"CHAPTER {m_ch.group(1)}:"] = printed_pg

        m_sec = re.match(r"^(\d+\.\d+)\s+[A-Z]", ln)
        if m_sec:
            page_map[m_sec.group(1)] = printed_pg

        if ln == "REFERENCES":
            page_map["REF"] = printed_pg

        m_app = re.match(r"^APPENDIX ([A-F]):", ln)
        if m_app:
            page_map[f"APP_{m_app.group(1)}"] = printed_pg

        m_fig = re.match(r"^Figure (\d+\.\d+)\.", ln)
        if m_fig:
            page_map[f"Fig {m_fig.group(1)}"] = printed_pg

        m_tbl = re.match(r"^Table ([A-Z0-9]+\.\d+)\.", ln)
        if m_tbl:
            page_map[f"Table {m_tbl.group(1)}"] = printed_pg

# Ensure CHAPTER labels in TOC match too
for i in range(1, 8):
    if f"CHAPTER {i}" in page_map:
        page_map[f"{i}.1"] = page_map.get(f"{i}.1", page_map[f"CHAPTER {i}"])

with open("report_page_map.json", "w", encoding="utf-8") as f:
    json.dump(page_map, f, indent=2, sort_keys=True)

print(f"Extracted {len(page_map)} exact page mappings -> report_page_map.json")
