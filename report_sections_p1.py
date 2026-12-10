"""
Part 1 of Full Project Report Content:
- Front Matter (Cover, Certificate, Declaration, Acknowledgement, Abstract, TOC, LOF, LOT, Abbreviations)
- Chapter 1: Introduction
- Chapter 2: Literature Survey
- Chapter 3: System Analysis and Requirements
- Chapter 4: System Design and Architecture
"""

import os
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from report_builder_helpers import (
    add_run, add_chapter_heading, add_section_heading, add_subsection_heading,
    add_para, add_bullet, add_styled_table, add_figure, clear_header_footer,
    configure_page_margins, setup_chapter_header_footer
)

HEADER_TITLE = "AQUA-SIGHT: RIVER WATER QUALITY AND POLLUTION HOTSPOT ANALYTICS PLATFORM"


def add_university_header(doc):
    for txt, sz, bold, sp_after in [
        ("Dayananda Sagar University", 22, True, 2),
        ("School of Engineering", 16, True, 2),
        ("Devarakaggalahalli, Harohalli, Kanakapura Road, Bengaluru, Karnataka – 562112", 9.5, True, 16),
        ("Department of Computer Science & Technology", 15, True, 14),
    ]:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(sp_after)
        add_run(p, txt, size=sz, bold=bold)


def build_front_matter(doc, page_map):
    # =========================================================================
    # PAGE 1: COVER / TITLE PAGE
    # =========================================================================
    add_university_header(doc)

    p_course = doc.add_paragraph()
    p_course.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_course.paragraph_format.space_before = Pt(6)
    p_course.paragraph_format.space_after = Pt(12)
    add_run(p_course, "Interactive Data Visualization & Analytics", size=12, bold=True)

    p_lbl = doc.add_paragraph()
    p_lbl.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_lbl.paragraph_format.space_after = Pt(10)
    add_run(p_lbl, "Project Report on", size=11, bold=True)

    p_proj = doc.add_paragraph()
    p_proj.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_proj.paragraph_format.space_after = Pt(22)
    add_run(p_proj, "AQUA-SIGHT: RIVER WATER QUALITY AND\nPOLLUTION HOTSPOT ANALYTICS PLATFORM", size=15, bold=True)

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_after = Pt(10)
    add_run(p_sub, "Submitted By", size=10, bold=True)

    p_stu = doc.add_paragraph()
    p_stu.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_stu.paragraph_format.space_after = Pt(34)
    add_run(p_stu, "CHAITANYA [STUDENT USN]\n[TEAM MEMBER NAME] [USN]", size=11.5, bold=True)

    p_sup = doc.add_paragraph()
    p_sup.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sup.paragraph_format.space_after = Pt(12)
    add_run(p_sup, "Under the supervision of", size=11, bold=True)

    p_guide = doc.add_paragraph()
    p_guide.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_guide.paragraph_format.space_after = Pt(4)
    add_run(
        p_guide,
        "[Guide Name]\nAssociate Professor,\nDepartment of Computer Science and Technology\nAY 2026-2027",
        size=11.5, bold=True
    )

    doc.add_page_break()

    # =========================================================================
    # PAGE 2: CERTIFICATE
    # =========================================================================
    add_university_header(doc)

    p_cert_h = doc.add_paragraph()
    p_cert_h.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cert_h.paragraph_format.space_before = Pt(10)
    p_cert_h.paragraph_format.space_after = Pt(14)
    add_run(p_cert_h, "CERTIFICATE", size=15, bold=True)

    add_para(
        doc,
        "This is to certify that the project entitled “Aqua-Sight: River Water Quality and Pollution Hotspot Analytics Platform” is a bonafide work carried out by Chaitanya ([STUDENT USN]) in partial fulfilment of the academic requirements for the award of the degree of Bachelor of Technology in Computer Science and Technology, during the academic year 2026-2027.",
        space_after=10, size=11
    )
    add_para(
        doc,
        "The work documented in this report describes the Aqua-Sight spatio-temporal data processing pipeline, bounded Water Quality Index formulation, machine learning prediction suite, and containerized Streamlit decision-support platform verified against Central Pollution Control Board historical records. The final assessment and acceptance of the project are subject to the university evaluation process.",
        space_after=48, size=11
    )

    # Signature grid table (borderless)
    sig_tbl = doc.add_table(rows=1, cols=2)
    sig_tbl.autofit = False
    for idx, txt in enumerate([
        "[Guide Name]\nAssociate Professor\nDepartment of CST\nDayananda Sagar University",
        "Dr. M Shahina Parveen\nProfessor & Chairperson\nDepartment of CST\nDayananda Sagar University"
    ]):
        c = sig_tbl.cell(0, idx)
        c.width = Inches(3.15)
        p = c.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT if idx == 0 else WD_ALIGN_PARAGRAPH.RIGHT
        add_run(p, txt, size=10.5, bold=True)

    doc.add_page_break()

    # =========================================================================
    # PAGE 3: DECLARATION
    # =========================================================================
    add_university_header(doc)

    p_dec_h = doc.add_paragraph()
    p_dec_h.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_dec_h.paragraph_format.space_before = Pt(8)
    p_dec_h.paragraph_format.space_after = Pt(12)
    add_run(p_dec_h, "DECLARATION", size=15, bold=True)

    add_para(
        doc,
        "We, Chaitanya ([STUDENT USN]), are students of B.Tech in Computer Science and Technology at the School of Engineering, Dayananda Sagar University. We hereby declare that the project titled “AQUA-SIGHT: River Water Quality and Pollution Hotspot Analytics Platform” has been carried out by us and submitted in partial fulfilment of the requirements for the award of the degree of Bachelor of Technology in Computer Science and Technology during the academic year 2026–2027.",
        space_after=18, size=11
    )

    p_sd = doc.add_paragraph()
    p_sd.paragraph_format.space_after = Pt(6)
    add_run(p_sd, "Student Details:", size=11, bold=True)

    add_styled_table(
        doc, "",
        ["Sl. No.", "USN", "Name", "Signature"],
        [
            ["1", "[STUDENT USN]", "Chaitanya", ""],
            ["2", "[TEAMMATE USN]", "[Team Member Name]", ""]
        ],
        [0.8, 1.7, 2.2, 1.6], font_size=10
    )

    p_place = doc.add_paragraph()
    p_place.paragraph_format.space_before = Pt(36)
    add_run(p_place, "Place: Bengaluru\n\nDate:", size=11)

    doc.add_page_break()

    # =========================================================================
    # PAGE 4: ACKNOWLEDGEMENT
    # =========================================================================
    p_ack_h = doc.add_paragraph()
    p_ack_h.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_ack_h.paragraph_format.space_before = Pt(6)
    p_ack_h.paragraph_format.space_after = Pt(16)
    add_run(p_ack_h, "ACKNOWLEDGEMENT", size=15, bold=True)

    for para_txt in [
        "It is a great pleasure for us to acknowledge the assistance and support of many individuals who have been responsible for the successful completion of this project work.",
        "First, we take this opportunity to express our sincere gratitude to the School of Engineering, Dayananda Sagar University, for providing us with an enriching academic environment to pursue our Bachelor's degree.",
        "We would like to thank Dr. Udaya Kumar Reddy K. R., Dean, School of Engineering, Dayananda Sagar University, for his constant encouragement and expert advice. We also express our sincere thanks to Dr. M Shahina Parveen, Chairperson, Department of Computer Science and Technology, Dayananda Sagar University, for providing the right academic guidance that made our work possible.",
        "We are deeply grateful to our project supervisor for sparing valuable time to guide us at every step of our engineering design, data processing verification, predictive modeling, and evaluation, which paved the way for smooth progress and fruitful completion of the project.",
        "Finally, we thank our family and friends who supported us throughout the semester, and we acknowledge the public water quality monitoring archives published by the Central Pollution Control Board (CPCB) that formed the empirical foundation of this work."
    ]:
        add_para(doc, para_txt, space_after=10, size=11)

    doc.add_page_break()

    # =========================================================================
    # PAGE 5: ABSTRACT
    # =========================================================================
    p_abs_h = doc.add_paragraph()
    p_abs_h.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_abs_h.paragraph_format.space_before = Pt(4)
    p_abs_h.paragraph_format.space_after = Pt(12)
    add_run(p_abs_h, "ABSTRACT", size=15, bold=True)

    for para_txt in [
        "Aqua-Sight is a national river water quality analytics and pollution hotspot intelligence platform built to transform raw, fragmented environmental spreadsheets into an interactive decision-support workspace. Surface water governance in India often stalls on two practical hurdles: archival monitoring tables lack clean geographic coordinates or standardized state labels, and statutory Biochemical Oxygen Demand (BOD5) laboratory assays require a five-day incubation window that delays emergency field intervention. Aqua-Sight ingests 1,991 historical monitoring records from the Central Pollution Control Board (CPCB) spanning 2003 through 2014, validates numeric water chemistry fields, and prepares a repeatable analytical pipeline.",
        "The local engineering pipeline executes automated state recovery, river basin extraction, deterministic geocoding, and composite Water Quality Index (WQI) scoring via Python. Out of 1,991 raw station-year rows, 761 missing state strings are resolved by cross-referencing station codes and location keywords, leaving only 20 records in a fallback inter-state category and 1,988 verified observations across 439 unique station codes. Regular-expression matching parses 196 distinct river labels across major Indian catchments, while MD5 hash-jittered spatial anchoring places every station within Indian territorial bounds without visual overlap.",
        "To stop single extreme bacterial or transcription spikes—such as raw total coliform readings exceeding 511 million MPN/100ml or anomalous raw pH entries of 67,115—from blowing up composite scores, the index engine caps every parameter sub-index at 250.0 under a Weighted Arithmetic Water Quality Index (WAWQI) formulation. Statutory hotspot screening isolates 548 critical pollution events (27.57% of records) breaching BOD (>5.0 mg/L), Dissolved Oxygen (<4.0 mg/L), total coliform (>5,000 MPN/100ml), or WQI (>100.0) limits, contrasting chronically polluted rivers such as Ghaggar (92.1% hotspots) and Damanganga (mean BOD 24.39 mg/L) against clean Western Ghats catchments like Chaliyar and Khandepar (0.0% hotspots).",
        "On the predictive intelligence side, benchmarking four supervised regression models over 1,654 complete chemical profiles establishes that non-linear tree ensembles significantly outperform linear baselines: Random Forest achieves test R² = 0.8542 (MAE = 9.5991, 5-fold CV R² = 0.8612 ± 0.0031) compared to Ridge Regression at R² = 0.2715. Feature importance analysis shows BOD drives 70.43% of index splits. Most practically, a reduced-feature Zero-BOD Random Forest trained solely on five instant field-probe measurements (temperature, DO, pH, conductivity, nitrate) retains R² = 0.7698, while a companion classifier predicts hotspot violations at 92.75% accuracy, 96.97% precision, and 0.9618 ROC-AUC.",
        "The complete system is exposed through a six-tab Streamlit dashboard packaged with Docker, Docker Compose, an automated Section 33A statutory compliance notice generator, and a four-stage end-to-end verification suite (test_system_e2e.py). Following the supplied seven-chapter engineering index, this report documents requirements, system design, mathematical formulations, module implementation, empirical charts, deployment configuration, limitations, references, and appendices while carefully separating measured observations from deployment assumptions."
    ]:
        add_para(doc, para_txt, space_after=8, size=10.5, line_spacing=1.28)

    p_kw = doc.add_paragraph()
    p_kw.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_kw.paragraph_format.space_before = Pt(4)
    add_run(
        p_kw,
        "Keywords: Aqua-Sight, Water Quality Index (WAWQI), pollution hotspot detection, Random Forest, Zero-BOD rapid sensing, CPCB, Streamlit, Plotly, Folium, Docker, environmental analytics.",
        size=10.5
    )

    doc.add_page_break()

    # =========================================================================
    # PAGES 6–7: TABLE OF CONTENTS
    # =========================================================================
    p_toc_h = doc.add_paragraph()
    p_toc_h.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_toc_h.paragraph_format.space_after = Pt(10)
    add_run(p_toc_h, "TABLE OF CONTENTS", size=14, bold=True)

    toc_entries = [
        ("CHAPTER 1: INTRODUCTION", "1.1", True),
        ("1.1 Introduction to the Project", "1.1", False),
        ("1.2 Background and Motivation", "1.2", False),
        ("1.3 Problem Statement", "1.3", False),
        ("1.4 Objectives of the Project", "1.4", False),
        ("1.5 Scope of the Project", "1.5", False),
        ("1.6 Existing System and Its Limitations", "1.6", False),
        ("1.7 Proposed System and Its Advantages", "1.7", False),
        ("1.8 Organization of the Report", "1.8", False),
        ("CHAPTER 2: LITERATURE SURVEY", "2.1", True),
        ("2.1 Introduction", "2.1", False),
        ("2.2 Review of Existing Research and Related Systems", "2.2", False),
        ("2.3 Comparative Analysis of Existing Solutions", "2.3", False),
        ("2.4 Limitations of Existing Approaches", "2.4", False),
        ("2.5 Research Gaps Identified", "2.5", False),
        ("2.6 Technological Advancements in the Proposed Domain", "2.6", False),
        ("2.7 Summary", "2.7", False),
        ("CHAPTER 3: SYSTEM ANALYSIS AND REQUIREMENTS", "3.1", True),
        ("3.1 Introduction", "3.1", False),
        ("3.2 Requirement Analysis", "3.2", False),
        ("3.3 Functional Requirements", "3.3", False),
        ("3.4 Non-Functional Requirements", "3.4", False),
        ("3.5 Hardware Requirements", "3.5", False),
        ("3.6 Software Requirements", "3.6", False),
        ("3.7 Feasibility Study", "3.7", False),
        ("3.8 User Roles and Use Cases", "3.8", False),
        ("3.9 Summary", "3.9", False),
        ("CHAPTER 4: SYSTEM DESIGN AND ARCHITECTURE", "4.1", True),
        ("4.1 Introduction", "4.1", False),
        ("4.2 Overall System Architecture", "4.2", False),
        ("4.3 Containerized and Cloud Deployment Architecture", "4.3", False),
        ("4.4 System Modules and Their Functionalities", "4.4", False),
        ("4.5 Machine Learning and Predictive Workflow", "4.5", False),
        ("4.6 Algorithms and Models Used", "4.6", False),
        ("4.7 Database and Storage Design", "4.7", False),
        ("4.8 Data Flow Diagram", "4.8", False),
        ("4.9 UML Diagrams", "4.9", False),
        ("4.10 Interface and Export Integration Design", "4.10", False),
        ("4.11 Summary", "4.11", False),
        ("CHAPTER 5: SYSTEM IMPLEMENTATION", "5.1", True),
        ("5.1 Introduction", "5.1", False),
        ("5.2 Development Environment and Technology Stack", "5.2", False),
        ("5.3 Container Environment Setup and Configuration", "5.3", False),
        ("5.4 Implementation of System Modules", "5.4", False),
        ("5.5 Implementation of AI Models and Predictive Workflows", "5.5", False),
        ("5.6 Integration of Visualization and Export Services", "5.6", False),
        ("5.7 External Dataset and Regulatory Standard Integration", "5.7", False),
        ("5.8 Frontend Dashboard and Backend Pipeline Implementation", "5.8", False),
        ("5.9 Automated Verification and Testing Pipeline", "5.9", False),
        ("5.10 Deployment and Infrastructure Management", "5.10", False),
        ("5.11 Security, Data Validation and Governance Controls", "5.11", False),
        ("5.12 Summary", "5.12", False),
        ("CHAPTER 6: RESULTS AND DISCUSSION", "6.1", True),
        ("6.1 Introduction", "6.1", False),
        ("6.2 Overview of the Developed System", "6.2", False),
        ("6.3 User Interface, Charts, Graphs and Terminal Screenshots", "6.3", False),
        ("6.4 Module-Wise Execution and Outputs", "6.4", False),
        ("6.5 ML-Generated Results and Observations", "6.5", False),
        ("6.6 Containerized Deployment and E2E Outcomes", "6.6", False),
        ("6.7 System Performance and Resource Utilization", "6.7", False),
        ("6.8 Deployment Cost and Resource Analysis", "6.8", False),
        ("6.9 Comparison with Existing Solutions", "6.9", False),
        ("6.10 Discussion of Results", "6.10", False),
        ("6.11 Summary", "6.11", False),
        ("CHAPTER 7: CONCLUSION AND FUTURE ENHANCEMENTS", "7.1", True),
        ("7.1 Project Summary", "7.1", False),
        ("7.2 Achievement of Project Objectives", "7.2", False),
        ("7.3 Key Findings and Contributions", "7.3", False),
        ("7.4 Limitations of the Proposed System", "7.4", False),
        ("7.5 Future Scope and Enhancements", "7.5", False),
        ("7.6 Conclusion", "7.6", False),
        ("REFERENCES", "REF", True),
        ("APPENDIX A: CONFIGURATION REFERENCE", "APP_A", True),
        ("APPENDIX B: INTERFACE CATALOGUE", "APP_B", True),
        ("APPENDIX C: TEST INVENTORY", "APP_C", True),
        ("APPENDIX D: DEPLOYMENT AND DATA ARTIFACT INVENTORY", "APP_D", True),
        ("APPENDIX E: LOCAL SETUP AND REPOSITORY STRUCTURE", "APP_E", True),
        ("APPENDIX F: PRODUCTION HARDENING CHECKLIST", "APP_F", True),
    ]

    for label, key, is_major in toc_entries:
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(1.5 if is_major else 0.5)
        p.paragraph_format.space_after = Pt(1.5 if is_major else 0.5)
        p.paragraph_format.line_spacing = 1.12
        if not is_major:
            p.paragraph_format.left_indent = Inches(0.25)
        tabs = p.paragraph_format.tab_stops
        tabs.add_tab_stop(Inches(6.3), WD_ALIGN_PARAGRAPH.RIGHT, leader=1) # dot leader!
        pg = str(page_map.get(key, page_map.get(label, "--")))
        add_run(p, f"{label}\t{pg}", size=10, bold=is_major)

    doc.add_page_break()

    # =========================================================================
    # PAGE 8: LIST OF FIGURES
    # =========================================================================
    p_lof = doc.add_paragraph()
    p_lof.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_lof.paragraph_format.space_after = Pt(10)
    add_run(p_lof, "LIST OF FIGURES", size=14, bold=True)

    fig_rows = [
        ["4.1", "Logical system architecture of Aqua-Sight", str(page_map.get("Fig 4.1", "--"))],
        ["4.2", "Local execution architecture", str(page_map.get("Fig 4.2", "--"))],
        ["4.3", "Target containerized and cloud deployment architecture", str(page_map.get("Fig 4.3", "--"))],
        ["4.4", "Observed workspace and container configuration architecture", str(page_map.get("Fig 4.4", "--"))],
        ["4.5", "Use-case diagram of Aqua-Sight", str(page_map.get("Fig 4.5", "--"))],
        ["4.6", "Local ETL cleaning, geocoding and WQI scoring workflow", str(page_map.get("Fig 4.6", "--"))],
        ["4.7", "Observed machine learning training and inference workflow", str(page_map.get("Fig 4.7", "--"))],
        ["4.8", "Data flow diagram of offline ETL/ML and online dashboard workflows", str(page_map.get("Fig 4.8", "--"))],
        ["4.9", "UML sequence view of Analyst and automated verification interactions", str(page_map.get("Fig 4.9", "--"))],
        ["6.1", "Aqua-Sight project repository and artifact layout", str(page_map.get("Fig 6.1", "--"))],
        ["6.2", "Geospatial distribution of monitoring stations and contamination hotspots", str(page_map.get("Fig 6.2", "--"))],
        ["6.3", "Contamination hotspot rates and mean BOD across major river basins", str(page_map.get("Fig 6.3", "--"))],
        ["6.4", "Physicochemical parameter and WQI Pearson correlation heatmap", str(page_map.get("Fig 6.4", "--"))],
        ["6.5", "Longitudinal 12-year temporal trajectory (2003–2014)", str(page_map.get("Fig 6.5", "--"))],
        ["6.6", "Water quality severity distribution donut chart (n = 1,988)", str(page_map.get("Fig 6.6", "--"))],
        ["6.7", "Statistical profiler terminal output (analyze_cleaned_data.py)", str(page_map.get("Fig 6.7", "--"))],
        ["6.8", "Machine learning benchmark terminal output (train_ml_models.py)", str(page_map.get("Fig 6.8", "--"))],
        ["6.9", "Aquatic life suffocation matrix (Dissolved Oxygen vs. log BOD)", str(page_map.get("Fig 6.9", "--"))],
        ["6.10", "Automated E2E system verification terminal output (test_system_e2e.py)", str(page_map.get("Fig 6.10", "--"))],
        ["6.11", "ML regression benchmark, MDI feature importance and fit scatter", str(page_map.get("Fig 6.11", "--"))],
        ["6.12", "CPCB Designated Best Use parameter compliance scorecard", str(page_map.get("Fig 6.12", "--"))],
    ]
    add_styled_table(doc, "", ["Figure No.", "Figure Description", "Page No."], fig_rows, [0.95, 4.45, 0.9], font_size=9.5)
    doc.add_page_break()

    # =========================================================================
    # PAGE 9: LIST OF TABLES
    # =========================================================================
    p_lot = doc.add_paragraph()
    p_lot.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_lot.paragraph_format.space_after = Pt(10)
    add_run(p_lot, "LIST OF TABLES", size=14, bold=True)

    tbl_rows = [
        ["1.1", "Project objectives and expected outcomes", str(page_map.get("Table 1.1", "--"))],
        ["2.1", "Comparison of existing solution categories", str(page_map.get("Table 2.1", "--"))],
        ["3.1", "Stakeholder analysis", str(page_map.get("Table 3.1", "--"))],
        ["3.2", "Functional requirements and verification approach", str(page_map.get("Table 3.2", "--"))],
        ["3.3", "Non-functional requirements and current assessment", str(page_map.get("Table 3.3", "--"))],
        ["3.4", "Recommended hardware specification", str(page_map.get("Table 3.4", "--"))],
        ["3.5", "Software requirements and technology versions", str(page_map.get("Table 3.5", "--"))],
        ["3.6", "Feasibility assessment", str(page_map.get("Table 3.6", "--"))],
        ["4.1", "Architectural layers and responsibilities", str(page_map.get("Table 4.1", "--"))],
        ["4.2", "System modules, functions and outputs", str(page_map.get("Table 4.2", "--"))],
        ["4.3", "WAWQI parameter weights, CPCB limits and statutory hotspot rules", str(page_map.get("Table 4.3", "--"))],
        ["4.4", "Principal data files, schemas and serialized artifacts", str(page_map.get("Table 4.4", "--"))],
        ["4.5", "Principal application interfaces and interactive endpoints", str(page_map.get("Table 4.5", "--"))],
        ["5.1", "Technology selection rationale", str(page_map.get("Table 5.1", "--"))],
        ["5.2", "Observed runtime and container environment configuration", str(page_map.get("Table 5.2", "--"))],
        ["5.3", "Automated pipeline verification and build stages", str(page_map.get("Table 5.3", "--"))],
        ["5.4", "Security, data integrity and governance control matrix", str(page_map.get("Table 5.4", "--"))],
        ["6.1", "Basin-level spatial contamination outcomes (rivers with >=10 samples)", str(page_map.get("Table 6.1", "--"))],
        ["6.2", "System modules and observed verification outcomes", str(page_map.get("Table 6.2", "--"))],
        ["6.3", "Observed dataset volume and ML execution metrics", str(page_map.get("Table 6.3", "--"))],
        ["6.4", "Deployment cost drivers and resource control measures", str(page_map.get("Table 6.4", "--"))],
        ["6.5", "Aqua-Sight compared with common monitoring approaches", str(page_map.get("Table 6.5", "--"))],
        ["6.6", "Objective traceability and observed results", str(page_map.get("Table 6.6", "--"))],
        ["7.1", "Project limitations and recommended actions", str(page_map.get("Table 7.1", "--"))],
        ["A.1", "Abbreviations and meanings", str(page_map.get("Table A.1", "--"))],
        ["A.2", "Environment and configuration parameters", str(page_map.get("Table A.2", "--"))],
        ["B.1", "Principal dashboard views and artifact interfaces", str(page_map.get("Table B.1", "--"))],
        ["D.1", "Deployment and workspace artifact inventory snapshot", str(page_map.get("Table D.1", "--"))],
    ]
    add_styled_table(doc, "", ["Table No.", "Table Description", "Page No."], tbl_rows, [0.95, 4.45, 0.9], font_size=9.5)
    doc.add_page_break()

    # =========================================================================
    # PAGE 10: LIST OF ABBREVIATIONS
    # =========================================================================
    p_loa = doc.add_paragraph()
    p_loa.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_loa.paragraph_format.space_after = Pt(12)
    add_run(p_loa, "LIST OF ABBREVIATIONS", size=14, bold=True)

    abbr_rows = [
        ["AI", "Artificial Intelligence"],
        ["AUC", "Area Under the Receiver Operating Characteristic Curve"],
        ["BIS", "Bureau of Indian Standards"],
        ["BOD", "Biochemical Oxygen Demand (5-day assay, mg/L)"],
        ["CETP", "Common Effluent Treatment Plant"],
        ["CPCB", "Central Pollution Control Board"],
        ["CSV", "Comma-Separated Values"],
        ["CV", "Cross-Validation (5-Fold)"],
        ["DO", "Dissolved Oxygen (mg/L)"],
        ["EC", "Electrical Conductivity (µmhos/cm)"],
        ["ETL", "Extract, Transform, Load"],
        ["GB", "Gradient Boosting Regressor"],
        ["GIS", "Geographic Information System"],
        ["JSON", "JavaScript Object Notation"],
        ["MAE", "Mean Absolute Error"],
        ["MD5", "Message-Digest Algorithm 5 (used for deterministic map jitter)"],
        ["MDI", "Mean Decrease in Impurity (Random Forest feature importance)"],
        ["ML", "Machine Learning"],
        ["MPN", "Most Probable Number (bacterial coliform count per 100 ml)"],
        ["NRCP", "National River Conservation Plan"],
        ["NWMP", "National Water Quality Monitoring Programme"],
        ["RF", "Random Forest"],
        ["RMSE", "Root Mean Squared Error"],
        ["SDG", "United Nations Sustainable Development Goal"],
        ["STP", "Sewage Treatment Plant"],
        ["SVR", "Support Vector Regressor"],
        ["UI", "User Interface"],
        ["WAWQI", "Weighted Arithmetic Water Quality Index"],
        ["WHS", "Water Health Score (0–100 inverted purity scale)"],
    ]
    add_styled_table(doc, "Table A.1. Abbreviations and meanings", ["Abbreviation", "Meaning"], abbr_rows, [1.5, 4.8], font_size=9.5)


def build_chapters_1_to_4(doc, fig_dir):
    # Start Chapter 1 on a fresh section with running headers and page numbers starting at 1
    sec = doc.add_section(2)  # NEW_PAGE
    configure_page_margins(sec)
    setup_chapter_header_footer(sec, HEADER_TITLE)
    # Restart page numbering at 1 for Chapter 1!
    pgNumType = sec._sectPr.find('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}pgNumType')
    if pgNumType is None:
        from docx.oxml import OxmlElement
        from docx.oxml.ns import qn
        pgNumType = OxmlElement('w:pgNumType')
        sec._sectPr.append(pgNumType)
    pgNumType.set('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}start', '1')

    # =========================================================================
    # CHAPTER 1: INTRODUCTION
    # =========================================================================
    add_chapter_heading(doc, 1, "INTRODUCTION")

    add_section_heading(doc, "1.1 Introduction to the Project")
    add_para(
        doc,
        "Aqua-Sight is a data visualization, spatial hotspot detection, and predictive analytics platform built to evaluate freshwater river health across India. Environmental analysts and regional pollution officers frequently inherit large, unorganized tabular monitoring archives that obscure geographic patterns and temporal shifts. Aqua-Sight turns raw Central Pollution Control Board (CPCB) surface water measurements into an organized, evidence-linked workflow: it ingests raw historical records, recovers missing state metadata, extracts river basin names, maps every monitoring reach onto geographic coordinates, scores water quality mathematically, and surfaces interactive dashboards alongside machine learning forecasts."
    )
    add_para(
        doc,
        "The implemented platform operates across two tightly coupled execution contexts. First, an offline Python engineering and training pipeline processes the raw Kaggle CPCB archive (water_dataX.csv), producing a sanitized geospatial dataset (cleaned_water_quality.csv) and serialized machine learning models (best_wqi_model.pkl and ml_model_artifacts.json). Second, an interactive six-tab Streamlit web application exposes interactive Plotly and Folium geospatial maps, basin comparison boxplots and radar profiles, 12-year longitudinal trend charts, CPCB standards compliance scorecards, a live AI simulation sandbox, and a statutory compliance notice generator."
    )
    add_para(
        doc,
        "In addition, Aqua-Sight is packaged with production container definitions (Dockerfile and docker-compose.yml) and an automated four-stage verification script (test_system_e2e.py). The platform does not attempt to replace wet-chemistry laboratory accreditation or issue legally binding sanctions automatically; rather, it converts static archives into rapid, repeatable screening signals that help engineers prioritize field sampling and remediation."
    )

    add_section_heading(doc, "1.2 Background and Motivation")
    add_para(
        doc,
        "Surface rivers supply irrigation water, industrial cooling, municipal drinking intake, and ecological habitat across densely populated Indian watersheds. Under India's National Water Quality Monitoring Programme (NWMP), state boards track physical, chemical, and bacteriological metrics across hundreds of river stations. Yet despite regular field sampling, raw multi-year tables remain hard to interpret quickly. A reviewer scanning hundreds of rows in a spreadsheet cannot immediately tell whether high contamination reflects isolated seasonal runoff, chronic municipal sewage loading, or localized industrial effluent along a single river corridor."
    )
    add_para(
        doc,
        "Data anomalies worsen the analytical hurdle. When we inspected the 1,991 raw monitoring entries spanning 2003 through 2014, 761 rows contained literal 'NAN' strings in the state field, scattered entries held shifted station descriptions inside the state column, and numerical columns showed extreme outliers—including raw pH values reaching 67,115.0 and total coliform counts surpassing 511 million MPN/100ml. Furthermore, classical five-day Biochemical Oxygen Demand (BOD5) testing takes 120 hours of dark laboratory incubation at 20°C before results return, creating a serious delay whenever rapid spill triage is needed. Aqua-Sight was motivated by the need to unify automated cleaning, outlier-bounded water quality indexing, interactive visual discovery, and zero-BOD surrogate prediction inside a single open-source workspace."
    )

    add_section_heading(doc, "1.3 Problem Statement")
    add_para(
        doc,
        "Conventional river water monitoring relies on disconnected annual PDF bulletins, manual spreadsheet filtering, and slow laboratory assays. Analysts have to cross-reference station codes against geographic directories manually, compute composite Water Quality Index (WQI) scores in ad-hoc scripts that often blow up when bacterial counts spike, and switch between static charts that hide multi-year trends across river basins. Worse, emergency response stalls during the five-day BOD incubation gap because field officers lack calibrated predictive models that estimate water quality from instant electrochemical probe readings."
    )
    add_para(
        doc,
        "The core problem addressed by Aqua-Sight is the absence of a reproducible, visually interactive, and mathematically bounded analytics platform that sanitizes messy multi-year CPCB monitoring records without discarding incomplete entries, detects statutory contamination hotspots reliably, visualizes cross-river and longitudinal shifts from 2003 to 2014, and forecasts both composite WQI and violation risk in sub-second time even when laboratory BOD measurements are unavailable."
    )

    add_section_heading(doc, "1.4 Objectives of the Project")
    add_para(
        doc,
        "The primary objectives of Aqua-Sight are to ingest raw CPCB river monitoring records and clean transcription anomalies without losing historical coverage; recover missing state labels via station-code mapping and regex keyword heuristics; parse canonical river basin names from unstructured text locations; synthesize deterministic geographic coordinates via MD5 hash-jittered anchors; compute a bounded Weighted Arithmetic Water Quality Index (WAWQI) and 0–100 Water Health Score; flag multi-parameter statutory hotspots; benchmark non-linear tree ensembles against linear regression baselines; train a zero-BOD rapid sensing model from instant probe variables plus a high-precision hotspot classifier; and deploy everything inside a containerized six-tab Streamlit dashboard with automated compliance reporting."
    )

    add_styled_table(
        doc,
        "Table 1.1. Project objectives and expected outcomes",
        ["Objective", "Expected outcome"],
        [
            ["Data ingestion & sanitization", "Clean 1,991 raw CPCB rows into 1,988 validated records; coerce numeric errors safely."],
            ["State & basin recovery", "Resolve 761 missing state entries and extract canonical names across 50+ Indian river basins."],
            ["Deterministic geocoding", "Assign reproducible coordinates within Indian territorial bounds using anchors and MD5 jitter."],
            ["Bounded WQI scoring", "Cap parameter sub-indices at 250.0 to prevent extreme coliform/pH outliers from skewing WQI."],
            ["Hotspot identification", "Flag stations breaching CPCB limits (BOD>5, DO<4, Coliform>5,000, or WQI>100)."],
            ["ML regression & Zero-BOD sensing", "Achieve R² > 0.85 with full features and R² > 0.75 without 5-day laboratory BOD."],
            ["High-precision triage classifier", "Classify hotspot violations with >90% accuracy and >95% precision to limit false alarms."],
            ["Web GIS & audit deployment", "Provide 6-tab Streamlit dashboard, Section 33A notice generator, Docker configs, and E2E tests."],
        ],
        [2.2, 4.1]
    )

    add_section_heading(doc, "1.5 Scope of the Project")
    add_para(
        doc,
        "The implemented workspace spans offline ETL (process_water_data.py), statistical profiling (analyze_cleaned_data.py), supervised model training (train_ml_models.py), automated verification (test_system_e2e.py), and an interactive Streamlit web application (app.py). The dataset covers 1,988 validated monitoring records collected across 439 station codes between 2003 and 2014. All six analytical dashboard tabs—Geospatial Hotspot Explorer, River & Location Variations, Temporal Dynamics (2003–2014), WQI Diagnostic & Standards Compliance, AI/ML Predictive Intelligence, and Analyst Report & Data Export—are fully functional and support dynamic filtering by year range, state, river basin, and hotspot severity."
    )
    add_para(
        doc,
        "At the same time, clear boundaries define what the current project does not claim. Historical records end at 2014 and do not include live real-time telemetry streams from 2015–2026 sensors, heavy-metal assays (such as arsenic, chromium, or lead), or microplastic concentrations. Geographic coordinates represent deterministic basin/town anchor reconstructions with ±5 km to ±25 km hash jittering rather than GPS-surveyed bankside coordinates. Finally, Docker container manifests are provided and verified statically, while live local verification was executed directly in the Windows Python 3.14 runtime rather than inside a live cloud Kubernetes cluster."
    )

    add_section_heading(doc, "1.6 Existing System and Its Limitations")
    add_para(
        doc,
        "Existing environmental reporting workflows rely heavily on static PDF compliance tables published annually by pollution boards, manual spreadsheet sorting, or licensed desktop GIS suites such as ArcGIS and QGIS. While desktop GIS excels at map rendering, it demands manual shapefile curation, offers no built-in machine learning inference, and remains inaccessible to field teams without desktop licenses. Conversely, most published academic water-quality ML papers focus on 10 to 50 pristine stations along a single river reach, avoiding messy multi-state archival recovery or outlier bounding."
    )
    add_para(
        doc,
        "Furthermore, relying on raw unbounded arithmetic WQI formulas fails whenever municipal drains inject bacterial spikes exceeding 10^6 MPN/100ml: an unbounded coliform sub-index dwarfs dissolved oxygen and pH completely, masking subtle chemical recovery or deterioration elsewhere. And because standard monitoring depends on five-day laboratory BOD5 values, existing workflows react days after an acute pollution plume has already moved downstream."
    )

    add_section_heading(doc, "1.7 Proposed System and Its Advantages")
    add_para(
        doc,
        "Aqua-Sight resolves these bottlenecks through an automated five-tier pipeline. First, automated sanitization preserves 99.8% of raw records (1,988 of 1,991) by recovering 761 blank state strings rather than dropping incomplete rows. Second, sub-index capping (q_i <= 250.0) keeps composite WQI mathematically bounded between 0.2 and 205.5 even when raw coliform hits 511 million or pH glitches occur. Third, multi-parameter hotspot rules defeat eclipsing by flagging any single parameter exceedance independently."
    )
    add_para(
        doc,
        "Fourth, Random Forest ensembles capture non-linear chemical dynamics far better than linear models (R² = 0.8542 vs. Ridge 0.2715), while our reduced five-probe Zero-BOD model restores immediate triage capability (R² = 0.7698) without waiting five days for lab incubation. Fifth, wrapping every engine inside a single Streamlit interface lets officers inspect spatial hotspots, compare rivers, test what-if chemical scenarios, and export Section 33A compliance notices in seconds."
    )

    add_section_heading(doc, "1.8 Organization of the Report")
    add_para(
        doc,
        "Chapter 1 introduces the Aqua-Sight platform, environmental motivation, objectives, and project boundaries. Chapter 2 surveys academic water-quality indexing methods, post-2023 machine learning benchmarks, and persistent research gaps. Chapter 3 details stakeholder needs, functional and non-functional requirements, hardware/software baselines, and feasibility. Chapter 4 documents the logical, local, and containerized architectures, mathematical equations, ML workflows, and UML diagrams. Chapter 5 describes module implementation, verification tests, and governance controls. Chapter 6 presents full empirical charts, geospatial discoveries, temporal trends, ML results, and terminal evidence. Chapter 7 summarizes key contributions, honest limitations, and future enhancements, followed by References and Appendices A through F."
    )

    doc.add_page_break()

    # =========================================================================
    # CHAPTER 2: LITERATURE SURVEY
    # =========================================================================
    add_chapter_heading(doc, 2, "LITERATURE SURVEY")

    add_section_heading(doc, "2.1 Introduction")
    add_para(
        doc,
        "This chapter examines the mathematical, statistical, and computational literature underpinning river water quality assessment and predictive environmental analytics. Assessing surface water across large river networks integrates four distinct research threads: composite Water Quality Index (WQI) formulations, statutory threshold screening against eclipsing bias, non-linear machine learning over hydro-chemical predictors, and interactive geospatial decision-support dashboards."
    )

    add_section_heading(doc, "2.2 Review of Existing Research and Related Systems")
    add_para(
        doc,
        "Composite water quality indexing began with Horton and was formalized widely by Brown et al. [3], who introduced the Weighted Arithmetic Water Quality Index (WAWQI) to condense multiple physical and biological measurements into a single interpretable score. Subsequent regional adaptations calibrated parameter weights and permissible standards to national water-use regulations established by the Central Pollution Control Board (CPCB) [1], the Bureau of Indian Standards (IS 10500:2012) [4], and the World Health Organization (WHO) [7]. Under CPCB Designated Best Use Class B (outdoor bathing), safe surface water requires Dissolved Oxygen >= 5.0 mg/L, BOD <= 3.0 mg/L, pH between 6.5 and 8.5, and Total Coliform <= 500 MPN/100ml."
    )
    add_para(
        doc,
        "While additive arithmetic indices remain popular among Indian regulatory agencies, researchers have documented severe sensitivity to extreme outliers. In 2023, Patel et al. [5] analyzed multi-parameter river archives and proved that unbounded sub-index formulas suffer catastrophic inflation whenever microbial counts or chemical spills exceed standard thresholds by several orders of magnitude. Their recommendation—applying upper bounds to individual parameter sub-indices—preserves composite score readability without erasing genuine contamination severity."
    )
    add_para(
        doc,
        "In parallel, machine learning studies published between 2023 and 2024 reshaped how water indices are estimated. Kumar et al. [6] evaluated linear regression, Support Vector Machines, neural networks, and tree-based ensembles across dynamic river basins in 2024, demonstrating that Random Forest and Gradient Boosting consistently outperform linear baselines because dissolved oxygen depletion, pH buffering, and temperature-dependent saturation follow sharp non-linear thresholds. Addressing operational field delays, Sharma and Roy [2] showed in 2023 that instant physical probe metrics (DO, pH, electrical conductivity, temperature) capture more than 75% of WQI variance, validating surrogate estimation when five-day BOD incubation data is unavailable."
    )

    add_section_heading(doc, "2.3 Comparative Analysis of Existing Solutions")
    add_para(
        doc,
        "Table 2.1 compares five common categories of water-quality assessment solutions across strengths, practical limitations, and how Aqua-Sight addresses the combined engineering challenge."
    )

    add_styled_table(
        doc,
        "Table 2.1. Comparison of existing solution categories",
        ["Solution category", "Strengths", "Limitations", "Aqua-Sight contribution"],
        [
            ["Manual CPCB PDF reports", "Official statutory credibility and multi-year records.", "Static tables, no interactive map, 5-day BOD reporting delay.", "Unifies interactive GIS filtering, trend charts, and rapid triage."],
            ["Desktop GIS (ArcGIS/QGIS)", "Rich cartographic layering and spatial querying.", "Requires desktop licenses, manual shapefiles, no built-in ML.", "Browser-accessible Plotly/Folium maps integrated with RF models."],
            ["Unbounded WAWQI scripts", "Simple formula aligned with local CPCB weights.", "Single coliform spikes blow up scores past meaningful scales.", "Caps sub-indices at 250.0 plus multi-parameter hotspot flags."],
            ["Academic ML prototypes", "Strong local R² accuracy on clean 20–50 station cohorts.", "Rarely handle dirty archival CSVs or offer user interfaces.", "Cleans 1,991 messy rows, benchmarks 4 models, exposes live UI."],
            ["Lab-dependent monitoring", "High analytical precision for BOD5 and coliform.", "120-hour incubation delay prevents real-time spill response.", "Zero-BOD 5-probe RF model delivers instant R² = 0.7698 screening."],
        ],
        [1.35, 1.55, 1.65, 1.75]
    )

    add_section_heading(doc, "2.4 Limitations of Existing Approaches")
    add_para(
        doc,
        "Existing workflows break down at three seams. First, raw public archives suffer from inconsistent state spellings, blank fields, and missing coordinates, forcing researchers either to drop hundreds of historical rows or spend weeks cleaning spreadsheets manually. Second, linear statistical models mischaracterize non-linear aquatic interactions, producing weak fits when BOD and conductivity interact exponentially. Third, academic papers rarely ship end-to-end verification tests, containerized builds, or statutory audit workflows usable by regional boards."
    )

    add_section_heading(doc, "2.5 Research Gaps Identified")
    add_para(
        doc,
        "Synthesizing post-2023 literature reveals three clear engineering gaps: (1) the lack of an automated, deterministic recovery pipeline that preserves incomplete multi-state monitoring archives while bounding extreme outliers; (2) the need for explicit empirical comparison between full-feature WQI surrogates and practical zero-BOD probe models that eliminate five-day lab delays; and (3) the absence of a precision-tuned hotspot classifier embedded directly alongside interactive basin analytics and statutory notice generation."
    )

    add_section_heading(doc, "2.6 Technological Advancements in the Proposed Domain")
    add_para(
        doc,
        "Modern Python data ecosystems make it straightforward to bridge analytics and interactive deployment. Pandas and NumPy vectorize data sanitization; Scikit-Learn provides deterministic Random Forest, Gradient Boosting, SVR, and Ridge pipelines serialized cleanly with Joblib; Plotly and Folium deliver hardware-accelerated Carto-Positron scatter maps and interactive zoomable charts; and Streamlit turns Python scripts into responsive multi-tab web applications containerizable via lightweight Docker images."
    )

    add_section_heading(doc, "2.7 Summary")
    add_para(
        doc,
        "Recent environmental engineering literature strongly favors bounded arithmetic indices paired with non-linear tree ensembles and surrogate in-situ sensing. Aqua-Sight synthesizes these findings into a cohesive national-scale analytics platform grounded in CPCB standards and validated against 1,988 cleaned records."
    )

    doc.add_page_break()

    # =========================================================================
    # CHAPTER 3: SYSTEM ANALYSIS AND REQUIREMENTS
    # =========================================================================
    add_chapter_heading(doc, 3, "SYSTEM ANALYSIS AND REQUIREMENTS")

    add_section_heading(doc, "3.1 Introduction")
    add_para(
        doc,
        "System analysis translates environmental governance needs into concrete software specifications, constraints, and verification criteria. Aqua-Sight serves water quality analysts, state pollution control officers, academic evaluators, and automated verification runners, each interacting with cleaned archives, ML predictors, and regulatory outputs."
    )

    add_section_heading(doc, "3.2 Requirement Analysis")
    add_para(
        doc,
        "To deliver reliable decision support, the platform must sanitize untrusted messy CSV inputs without crashing on text tokens or out-of-range measurements, enforce deterministic coordinate generation, calculate bounded WQI scores consistently across partial observations, separate clean basins from industrial or sewage hotspots, and run interactive inference in milliseconds. Table 3.1 outlines the primary stakeholder groups."
    )

    add_styled_table(
        doc,
        "Table 3.1. Stakeholder analysis",
        ["Stakeholder", "Interest", "Primary interaction"],
        [
            ["Data visualization analyst", "Uncover spatial, basin, and multi-year pollution trends.", "Filters dashboards, compares boxplots/radars, exports CSV datasets."],
            ["State pollution control officer", "Identify statutory hotspot breaches and issue notices.", "Inspects red hotspot markers, checks compliance cards, exports Sec 33A notices."],
            ["Field sampling engineer", "Screen river health quickly without 5-day lab lag.", "Tests probe readings in AI sandbox and Zero-BOD predictive models."],
            ["Project evaluator / reviewer", "Verify architectural rigor, ML benchmarks, and E2E proof.", "Inspects 6 dashboard tabs, verification suite outputs, and PPTX/reports."],
            ["DevOps / system maintainer", "Deploy reproducibly with predictable package versions.", "Runs Dockerfile, docker-compose.yml, and test_system_e2e.py."],
        ],
        [1.7, 2.2, 2.4]
    )

    add_section_heading(doc, "3.3 Functional Requirements")
    add_para(
        doc,
        "Twelve core functional requirements (FR-01 through FR-12) govern ingestion, geospatial mapping, mathematical scoring, machine learning inference, compliance reporting, and verification, as detailed in Table 3.2."
    )

    add_styled_table(
        doc,
        "Table 3.2. Functional requirements and verification approach",
        ["ID", "Requirement", "Verification approach"],
        [
            ["FR-01", "Ingest raw CPCB CSV archive (1,991 rows) and clean non-numeric strings.", "Run process_water_data.py; verify 1,988 valid rows output."],
            ["FR-02", "Recover missing state entries using station-code lookup and keywords.", "Inspect state column null count and fallback count (20 fallback)."],
            ["FR-03", "Extract canonical river names across 50+ basins via regex matching.", "Run test_river_extractor.py and check river distribution."],
            ["FR-04", "Synthesize deterministic coordinates via anchors and MD5 jitter.", "Assert all coordinates sit within Indian Lat/Lon bounds."],
            ["FR-05", "Compute bounded WAWQI (q_i <= 250) and 0–100 Water Health Score.", "Verify WQI range [0.2, 205.5] and WHS range [0.0, 99.8]."],
            ["FR-06", "Flag multi-parameter CPCB statutory hotspots.", "Confirm 548 hotspots (27.57%) flagged across 4 criteria."],
            ["FR-07", "Render interactive Plotly and Folium geospatial hotspot maps.", "Inspect Tab 1 interactive rendering and cluster toggles."],
            ["FR-08", "Provide cross-river boxplots, 6-axis radar, and correlation heatmap.", "Inspect Tab 2 visualizations over multi-river selection."],
            ["FR-09", "Display 12-year temporal trajectories (2003–2014) and basin trends.", "Inspect Tab 3 dual-axis chart and river selector."],
            ["FR-10", "Train and benchmark RF, GB, SVR, Ridge, Zero-BOD, and Hotspot Clf.", "Run train_ml_models.py; verify R²=0.8542 and AUC=0.9618."],
            ["FR-11", "Provide live 6-slider AI sandbox and interactive WQI calculator.", "Test slider inference in Tabs 4 and 5."],
            ["FR-12", "Generate Section 33A statutory notices, CSV, and PPTX exports.", "Inspect Tab 6 notice text box and download buttons."],
        ],
        [0.65, 3.25, 2.4]
    )

    add_section_heading(doc, "3.4 Non-Functional Requirements")
    add_para(
        doc,
        "Non-functional attributes govern numerical stability, analytical reproducibility, responsiveness, maintainability, portability, and auditability across local and containerized runs (Table 3.3)."
    )

    add_styled_table(
        doc,
        "Table 3.3. Non-functional requirements and current assessment",
        ["Quality attribute", "Requirement", "Current assessment"],
        [
            ["Numerical robustness", "Prevent single outlier spikes from inflating WQI.", "Implemented via q_i <= 250 bounding rule."],
            ["Reproducibility", "Deterministic coordinates and ML random splits.", "Implemented via MD5 hashing and random_state=42."],
            ["Performance & latency", "Sub-second dashboard filtering and ML inference.", "Cached @st.cache_data; single prediction < 50 ms."],
            ["Maintainability", "Separate ETL, ML training, UI, and E2E test modules.", "Modular Python scripts across root and data/."],
            ["Portability", "Run identically on Windows hosts and Linux containers.", "Dockerfile (python:3.11-slim) + requirements.txt."],
            ["Security & governance", "Safe input coercion; gateway auth if exposed publicly.", "Input coercion complete; gateway auth needed for public cloud."],
            ["Auditability", "Verify schema, bounds, and metrics automatically.", "test_system_e2e.py validates 4/4 checks automatically."],
        ],
        [1.55, 2.3, 2.45]
    )

    add_section_heading(doc, "3.5 Hardware Requirements")
    add_para(
        doc,
        "Although Aqua-Sight processes lightweight tabular archives efficiently on standard laptops, smooth multi-layer Plotly rendering and Random Forest training benefit from the recommended development specification in Table 3.4."
    )

    add_styled_table(
        doc,
        "Table 3.4. Recommended hardware specification",
        ["Component", "Recommended configuration", "Purpose"],
        [
            ["Processor", "64-bit dual-core minimum; quad-core preferred.", "Executes ETL scripts, Scikit-Learn trees, and Streamlit server."],
            ["Memory (RAM)", "8 GB minimum; 16 GB preferred.", "Holds Python runtime, Pandas frames, 6.2 MB RF model, and browser."],
            ["Storage", "At least 2 GB free disk space.", "Stores raw/cleaned CSVs, model binaries, figures, and Docker layers."],
            ["Network", "Internet access for map basemaps & package setup.", "Loads Carto-Positron / OpenStreetMap tiles in browser."],
            ["Display", "1366 x 768 or Full HD (1920 x 1080) recommended.", "Displays multi-column KPI banners, maps, and dual charts cleanly."],
        ],
        [1.3, 2.35, 2.65]
    )

    add_section_heading(doc, "3.6 Software Requirements")
    add_para(
        doc,
        "Table 3.5 summarizes the verified software stack used during development, testing, visualization, and container packaging."
    )

    add_styled_table(
        doc,
        "Table 3.5. Software requirements and technology versions",
        ["Software", "Version / configuration", "Role"],
        [
            ["Operating system", "Windows 11 host / Linux (Docker python:3.11-slim)", "Local execution and production container target."],
            ["Python", "Python 3.14 (local) / Python 3.11+ (Docker)", "Core runtime for ETL, ML training, UI, and tests."],
            ["Streamlit & UI", "streamlit >= 1.30.0 (verified 1.67.0)", "6-tab interactive web dashboard on port 8501."],
            ["Data processing", "pandas >= 2.0.0, numpy >= 1.24.0, scipy >= 1.11.0", "Vectorized sanitization, aggregation, and correlation."],
            ["Visualization", "plotly >= 5.18.0, folium >= 0.15.0, matplotlib 3.11", "Interactive maps, radar, quadrant plots, and figures."],
            ["Machine learning", "scikit-learn >= 1.3.0, joblib >= 1.3.0", "RF, GB, SVR, Ridge, Zero-BOD, and Classifier models."],
            ["Document & deck gen", "python-pptx >= 0.6.21, python-docx 1.2.0", "Automated PPTX decks and IEEE/University reports."],
            ["Containerization", "Docker & Docker Compose v3.8", "Reproducible isolated runtime with /app/data volume."],
        ],
        [1.4, 2.4, 2.5]
    )

    add_section_heading(doc, "3.7 Feasibility Study")
    add_para(
        doc,
        "Feasibility was evaluated across technical, operational, economic, schedule, and security dimensions (Table 3.6). Because every library is open-source and runs offline on standard CPU hardware, economic and technical feasibility are exceptionally strong."
    )

    add_styled_table(
        doc,
        "Table 3.6. Feasibility assessment",
        ["Dimension", "Assessment", "Supporting evidence / condition"],
        [
            ["Technical", "Highly feasible.", "All Python scripts, ML binaries, and Streamlit tabs run cleanly."],
            ["Operational", "Feasible for agency triage.", "Provides instant filtering, Zero-BOD estimates, and Sec 33A templates."],
            ["Economic", "Zero software licensing cost.", "100% open-source stack; optional low-cost container hosting."],
            ["Schedule", "100% milestones delivered.", "50%, 90%, and 100% evaluation deliverables and E2E tests verified."],
            ["Security", "Local baseline complete; cloud auth pending.", "Numeric input sanitization active; gateway auth needed for internet hosting."],
        ],
        [1.3, 1.85, 3.15]
    )

    add_section_heading(doc, "3.8 User Roles and Use Cases")
    add_para(
        doc,
        "Two primary actors interact with Aqua-Sight: the Environmental Analyst / Pollution Control Officer using the browser workspace, and the Automated Verification Runner / Field Telemetry Client exercising model inference and schema checks."
    )
    for uc in [
        "Filter 1,988 historical records dynamically by observation year (2003–2014), state, river basin, and hotspot status.",
        "Inspect interactive Plotly Carto-Positron and Folium cluster maps to isolate regional contamination hotspots.",
        "Compare basin physicochemical signatures via BOD/DO boxplots, 6-axis radar polygons, and Pearson correlation matrices.",
        "Evaluate 12-year longitudinal trajectories to separate policy recovery periods (2007–2012) from urban resurgence (2013–2014).",
        "Audit CPCB Class B compliance rates and inspect the log-scale DO vs. BOD Aquatic Suffocation Matrix.",
        "Simulate real-time sensor inputs inside the WQI Calculator (Tab 4) and Random Forest AI Sandbox (Tab 5).",
        "Generate formatted CPCB Section 33A Show Cause Notices (.txt) and download filtered CSV/PPTX artifacts (Tab 6).",
        "Execute automated four-stage E2E validation via test_system_e2e.py."
    ]:
        add_bullet(doc, uc)

    add_section_heading(doc, "3.9 Summary")
    add_para(
        doc,
        "Requirements analysis established clear functional targets around data recovery, mathematical outlier bounding, non-linear machine learning, rapid zero-BOD screening, and interactive compliance reporting while documenting realistic hardware, software, and governance constraints."
    )

    doc.add_page_break()

    # =========================================================================
    # CHAPTER 4: SYSTEM DESIGN AND ARCHITECTURE
    # =========================================================================
    add_chapter_heading(doc, 4, "SYSTEM DESIGN AND ARCHITECTURE")

    add_section_heading(doc, "4.1 Introduction")
    add_para(
        doc,
        "Aqua-Sight adopts a modular, layered architecture separating raw data engineering, composite mathematical scoring, machine learning training, and interactive presentation. This separation ensures that dashboard filtering never alters raw archival data, trained models load cleanly without re-fitting on every page refresh, and automated verification tests can audit data and model artifacts independently of the web UI."
    )

    add_section_heading(doc, "4.2 Overall System Architecture")
    add_para(
        doc,
        "The system processes information sequentially across five logical tiers: browser interaction, ETL sanitization and geocoding, bounded WAWQI computation, machine learning prediction, and regulatory output generation (Table 4.1). Figures 4.1 and 4.2 illustrate the logical data contract and local execution flow."
    )

    add_styled_table(
        doc,
        "Table 4.1. Architectural layers and responsibilities",
        ["Layer", "Component", "Responsibility"],
        [
            ["Presentation", "Streamlit (app.py) + Plotly + Folium", "Sidebar filters, KPI banner, 6 interactive tabs, maps, sliders."],
            ["Data access & caching", "@st.cache_data + Pandas", "Loads cleaned_water_quality.csv once; executes fast slice queries."],
            ["ETL & geocoding", "process_water_data.py", "Cleans text/numbers, recovers states, parses rivers, MD5 geocodes."],
            ["Mathematical engine", "compute_wqi() + hotspot rules", "Computes bounded WAWQI (q_i<=250), WHS (0–100), and flags."],
            ["ML intelligence", "train_ml_models.py + Joblib", "Trains RF, GB, SVR, Ridge, Zero-BOD RF, and Hotspot Classifier."],
            ["Verification", "test_system_e2e.py", "Asserts schema, Indian Lat/Lon bounds, live inference, and JSON."],
            ["Audit & export", "Tab 6 Notice Gen + CSV/PPTX", "Generates Section 33A compliance notices and downloadable files."],
        ],
        [1.45, 1.95, 2.9]
    )

    add_figure(
        doc, os.path.join(fig_dir, "fig4_1_logical_architecture.png"),
        "Figure 4.1. Logical system architecture of Aqua-Sight.",
        width_inches=6.15,
        description_para="Figure 4.1 depicts the logical architecture connecting user exploration in Streamlit through ETL recovery, bounded WAWQI calculation, and Random Forest inference to statutory compliance outputs."
    )

    add_figure(
        doc, os.path.join(fig_dir, "fig4_2_local_execution_arch.png"),
        "Figure 4.2. Local execution architecture.",
        width_inches=5.4,
        description_para="Figure 4.2 traces the local runtime execution path inside app.py, illustrating how sidebar filters slice cached data frames before feeding Plotly/Folium maps, serialized Random Forest prediction, and one-click exports."
    )

    add_section_heading(doc, "4.3 Containerized and Cloud Deployment Architecture")
    add_para(
        doc,
        "To ensure consistent deployment across university servers or cloud platforms, Aqua-Sight separates its target containerized deployment topology (Figure 4.3) from the currently observed local workspace and container configuration (Figure 4.4). In the target design, an HTTPS reverse proxy with authentication forwards traffic to a containerized Streamlit instance running on port 8501 inside a lightweight python:3.11-slim image, backed by a mounted /app/data volume and periodic /_stcore/health probes."
    )
    add_para(
        doc,
        "In the inspected local workspace, the Dockerfile, docker-compose.yml, and requirements.txt definitions are complete and verified on disk, while live dashboard execution and E2E verification run directly on the Windows host on port 8501 without an external gateway authorizer. Documenting this distinction explicitly ensures deployment claims match observed verification evidence."
    )

    add_figure(
        doc, os.path.join(fig_dir, "fig4_3_target_cloud_arch.png"),
        "Figure 4.3. Target containerized and cloud deployment architecture.",
        width_inches=6.15,
        description_para="Figure 4.3 shows the intended Docker/cloud deployment path behind a TLS reverse proxy, exposing port 8501 with mounted persistent data volumes and automated container health checks."
    )

    add_figure(
        doc, os.path.join(fig_dir, "fig4_4_observed_deployment_arch.png"),
        "Figure 4.4. Observed workspace and container configuration architecture.",
        width_inches=6.15,
        description_para="Figure 4.4 documents the actual verified components in the workspace alongside operational caveats such as local unauthenticated port 8501 access and the 2003–2014 dataset boundary."
    )

    add_figure(
        doc, os.path.join(fig_dir, "fig4_5_use_case_diagram.png"),
        "Figure 4.5. Use-case diagram of Aqua-Sight.",
        width_inches=6.0,
        description_para="Figure 4.5 defines the system boundary and the eight primary use cases exercised by environmental analysts, regulatory officers, and automated verification runners."
    )

    add_figure(
        doc, os.path.join(fig_dir, "fig4_6_etl_wqi_workflow.png"),
        "Figure 4.6. Local ETL cleaning, geocoding and WQI scoring workflow.",
        width_inches=6.15,
        description_para="Figure 4.6 illustrates the eight sequential steps inside process_water_data.py transforming 1,991 raw messy rows into 1,988 geocoded, WQI-scored records."
    )

    add_section_heading(doc, "4.4 System Modules and Their Functionalities")
    add_para(
        doc,
        "Each stage of the pipeline lives in a dedicated module with well-defined inputs and outputs, summarized in Table 4.2."
    )

    add_styled_table(
        doc,
        "Table 4.2. System modules, functions and outputs",
        ["Module", "Main functions", "Output"],
        [
            ["Data sanitizer (process_water_data.py)", "Coerce floats, strip newlines/NAN tokens, recover 761 missing states, normalize state names.", "Normalized state and chemical fields."],
            ["Basin & geocode engine", "Match 120+ known rivers via regex; apply MD5 hash jitter around river/state centroids.", "Canonical river names and Lat/Lon pairs."],
            ["Bounded WAWQI & hotspot engine", "Compute 6 parameter sub-indices capped at 250.0; evaluate 4 statutory violation criteria.", "WQI, Health Score (0–100), Hotspot flags."],
            ["ML training pipeline (train_ml_models.py)", "Train RF, GB, SVR, Ridge; run 5-fold CV; train Zero-BOD RF and Hotspot Classifier.", "best_wqi_model.pkl & ml_model_artifacts.json."],
            ["Visual analytics UI (app.py)", "Render 6 Streamlit tabs: Map, Basin Variations, Temporal Trends, Diagnostics, AI, Export.", "Interactive Web GIS on port 8501."],
            ["Statutory notice & verification", "Draft Section 33A Water Act directives; run 4-stage assertions in test_system_e2e.py.", "Downloadable .txt notice & test PASS logs."],
        ],
        [1.7, 2.5, 2.1]
    )

    add_section_heading(doc, "4.5 Machine Learning and Predictive Workflow")
    add_para(
        doc,
        "Machine learning training begins after dataset cleaning stabilizes. Starting from 1,988 sanitized rows, train_ml_models.py filters down to 1,654 complete records possessing non-null values across all six physicochemical features: temperature, dissolved oxygen, pH, conductivity, BOD, and nitrate. Using an 80/20 train-test split (1,323 training samples, 331 unseen test samples; random_state = 42), the script benchmarks four regressors alongside 5-fold cross-validation, fits a 100-tree Random Forest Hotspot Classifier, and builds a five-probe Zero-BOD surrogate regressor (Figure 4.7)."
    )

    add_figure(
        doc, os.path.join(fig_dir, "fig4_7_ml_pipeline_workflow.png"),
        "Figure 4.7. Observed machine learning training and inference workflow.",
        width_inches=6.15,
        description_para="Figure 4.7 outlines the verified ML workflow executed in train_ml_models.py, persisting Random Forest (R² = 0.8542) and evaluation artifacts for real-time Streamlit inference."
    )

    add_section_heading(doc, "4.6 Algorithms and Models Used")
    add_para(
        doc,
        "Composite water quality scoring implements the Bounded Weighted Arithmetic Water Quality Index (WAWQI). For each parameter i, the sub-index q_i is computed as 100 * |V_i - V_ideal| / |S_i - V_ideal| and bounded strictly to [0.0, 250.0]. For pH, asymmetric permissible tolerances scale alkaline deviations (pH >= 7.0) by 1.5 and acidic drops (pH < 7.0) by 0.5. Active weights sum dynamically over non-missing indicators at each station, preventing missing nitrate or coliform rows from pulling scores artificially downward. Water Health Score converts WQI onto an intuitive 0–100 purity scale via WHS = max(0, min(100, 100 - 0.65 * WQI)). Table 4.3 lists all weights, standards, and statutory hotspot bounds."
    )

    add_styled_table(
        doc,
        "Table 4.3. WAWQI parameter weights, CPCB limits and statutory hotspot rules",
        ["Parameter", "Ideal (V_ideal) / Standard (S_i)", "WAWQI Weight", "Hotspot Trigger Rule"],
        [
            ["Dissolved Oxygen (DO)", "V_ideal = 14.6 mg/L; S_i = 5.0 mg/L", "0.25", "DO < 4.0 mg/L (Hypoxia)"],
            ["Biochemical Oxygen Demand (BOD)", "V_ideal = 0.0 mg/L; S_i = 3.0 mg/L", "0.25", "BOD > 5.0 mg/L (Severe organic load)"],
            ["pH Level", "V_ideal = 7.0; S_i = 8.5 (alk) / 6.5 (acid)", "0.15", "Included via bounded sub-index q_ph"],
            ["Total / Fecal Coliform", "V_ideal = 0.0; S_i = 500 MPN/100ml", "0.15", "Total Coliform > 5,000 MPN/100ml"],
            ["Conductivity (EC)", "V_ideal = 0.0; S_i = 1,000 µmhos/cm", "0.10", "Included via bounded sub-index q_cond"],
            ["Nitrate + Nitrite", "V_ideal = 0.0; S_i = 20.0 mg/L", "0.10", "Included via bounded sub-index q_nitrate"],
            ["Composite WQI", "Derived weighted sum (q_i <= 250.0)", "Sum = 1.00", "WQI > 100.0 (Critical toxic threshold)"],
        ],
        [1.65, 1.85, 0.9, 1.9]
    )

    add_section_heading(doc, "4.7 Database and Storage Design")
    add_para(
        doc,
        "Rather than introducing heavy external database servers for a single-node analytical archive, Aqua-Sight uses structured CSV persistence for tabular transparency, Joblib binary serialization for the trained 100-tree Random Forest model, and JSON metadata storage for reproducible dashboard benchmarking (Table 4.4)."
    )

    add_styled_table(
        doc,
        "Table 4.4. Principal data files, schemas and serialized artifacts",
        ["Artifact / file", "Format / key structure", "Purpose"],
        [
            ["data/water_dataX.csv", "Latin-1 CSV; 1,991 raw rows, 12 raw columns.", "Original Kaggle CPCB river monitoring archive."],
            ["data/cleaned_water_quality.csv", "UTF-8 CSV; 1,988 rows, 21 engineered columns.", "Sanitized metrics, WQI, WHS, hotspot flags, Lat/Lon."],
            ["data/best_wqi_model.pkl", "Joblib serialized RandomForestRegressor (~6.2 MB).", "Drives real-time WQI prediction in Tab 5 sandbox."],
            ["data/ml_model_artifacts.json", "Structured JSON metadata & test sample records.", "Stores 4-model R²/MAE/RMSE, MDI, AUC, Zero-BOD scores."],
            ["CPCB_Statutory_Notice_*.txt", "Generated plain-text legal directive.", "Station-specific Section 33A show-cause draft."],
        ],
        [1.9, 2.0, 2.4]
    )

    add_section_heading(doc, "4.8 Data Flow Diagram")
    add_para(
        doc,
        "Figure 4.8 separates the offline engineering data flow from the online interactive dashboard flow. Offline scripts convert raw tabular dumps into validated datasets and trained models once; online requests filter the cached snapshot cleanly in memory without touching raw input files."
    )

    add_figure(
        doc, os.path.join(fig_dir, "fig4_8_data_flow_diagram.png"),
        "Figure 4.8. Data flow diagram of offline ETL/ML and online dashboard workflows.",
        width_inches=6.15,
        description_para="Figure 4.8 highlights how offline sanitization and ML serialization decouple heavy data preparation from sub-second online Streamlit queries."
    )

    add_section_heading(doc, "4.9 UML Diagrams")
    add_para(
        doc,
        "Figure 4.9 traces the end-to-end interaction sequence between an Environmental Analyst, the Streamlit UI, the in-memory data slicer, the serialized Random Forest model, and the statutory compliance exporter."
    )

    add_figure(
        doc, os.path.join(fig_dir, "fig4_9_uml_interactions.png"),
        "Figure 4.9. UML sequence view of Analyst and automated verification interactions.",
        width_inches=6.0,
        description_para="Figure 4.9 details the chronological message exchanges from sidebar selection and map rendering to live slider inference and regulatory document download."
    )

    add_section_heading(doc, "4.10 Interface and Export Integration Design")
    add_para(
        doc,
        "Table 4.5 catalogs the primary user-facing tabs, programmatic endpoints, and downloadable artifact interfaces exposed by the platform."
    )

    add_styled_table(
        doc,
        "Table 4.5. Principal application interfaces and interactive endpoints",
        ["Interface", "Mechanism / route", "Purpose"],
        [
            ["Streamlit Web UI", "HTTP GET/WebSocket on port 8501", "Serves 6 interactive analytical tabs and sidebar controls."],
            ["Container health check", "GET /_stcore/health", "Docker 30-second health probe verifying Streamlit readiness."],
            ["Geospatial Map Engine", "Plotly Scatter Map & Folium Cluster", "Carto-Positron and OpenStreetMap hotspot visualization."],
            ["Live AI Sandbox", "best_wqi_model.predict(6-vector)", "Real-time Random Forest WQI prediction from 6 sliders."],
            ["Filtered CSV Export", "Streamlit st.download_button", "Exports aquasight_filtered_river_water_quality.csv."],
            ["PPTX & Notice Export", "Sidebar & Tab 6 download buttons", "Downloads 50/90/100% PPTX decks and Sec 33A .txt notices."],
        ],
        [1.75, 2.0, 2.55]
    )

    add_section_heading(doc, "4.11 Summary")
    add_para(
        doc,
        "The architecture cleanly separates offline sanitization and ML training from online Streamlit visualization, ensuring deterministic spatial reproducibility, outlier-bounded mathematical scoring, and straightforward containerization."
    )

    doc.add_page_break()
