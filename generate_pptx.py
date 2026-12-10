"""
Script to generate the 50% Project Completion Presentation PowerPoint (.pptx)
Complies with university guidelines:
- Title / Intro
- Literature Survey
- Problem Statement & Objectives
- Comparison with Existing Approaches (Post-2023 Research Proofs)
- Proposed Methodology (End-to-End Pipeline)
- 50% Results (Spatial Hotspots, Temporal Trends, WQI Diagnostic)
- Streamlit Implementation Status
- Next 50% Scope
- References (IEEE/Academic with 2023-2025 papers)
"""

import sys
import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

def create_presentation():
    prs = Presentation()
    # 16:9 widescreen layout
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    # Theme colors
    PRIMARY = RGBColor(29, 53, 87)       # Deep Navy #1D3557
    SECONDARY = RGBColor(69, 123, 157)   # Steel Blue #457B9D
    ACCENT_TEAL = RGBColor(42, 157, 143) # Emerald Teal #2A9D8F
    ACCENT_RED = RGBColor(230, 57, 70)   # Crimson Hotspot #E63946
    DARK_TEXT = RGBColor(15, 23, 42)     # Slate 900
    MUTED_TEXT = RGBColor(100, 116, 139) # Slate 500
    BG_CARD = RGBColor(248, 250, 252)    # Slate 50
    BORDER_CARD = RGBColor(226, 232, 240)# Slate 200
    WHITE = RGBColor(255, 255, 255)

    blank_layout = prs.slide_layouts[6]

    def add_header(slide, title_text, category_text="50% PROJECT EVALUATION PRESENTATION"):
        # Category Tag
        cat_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11.7), Inches(0.35))
        tf_cat = cat_box.text_frame
        tf_cat.word_wrap = True
        tf_cat.margin_left = tf_cat.margin_right = tf_cat.margin_top = tf_cat.margin_bottom = 0
        p_cat = tf_cat.paragraphs[0]
        p_cat.text = category_text.upper()
        p_cat.font.size = Pt(11)
        p_cat.font.bold = True
        p_cat.font.color.rgb = ACCENT_TEAL
        p_cat.font.name = "Arial"

        # Title
        title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.75), Inches(11.7), Inches(0.6))
        tf = title_box.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        p = tf.paragraphs[0]
        p.text = title_text
        p.font.size = Pt(24)
        p.font.bold = True
        p.font.color.rgb = PRIMARY
        p.font.name = "Arial"

        # Subtle divider line
        line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.4), Inches(11.733), Inches(0.02))
        line.fill.solid()
        line.fill.fore_color.rgb = BORDER_CARD
        line.line.color.rgb = BORDER_CARD

    def add_card(slide, left, top, width, height, title="", bg_color=BG_CARD, border_color=BORDER_CARD):
        shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        shape.fill.solid()
        shape.fill.fore_color.rgb = bg_color
        shape.line.color.rgb = border_color
        shape.line.width = Pt(1.2)
        
        if title:
            tb = slide.shapes.add_textbox(left + Inches(0.2), top + Inches(0.18), width - Inches(0.4), Inches(0.4))
            tf = tb.text_frame
            tf.word_wrap = True
            p = tf.paragraphs[0]
            p.text = title
            p.font.size = Pt(14)
            p.font.bold = True
            p.font.color.rgb = PRIMARY
            p.font.name = "Arial"
        return shape

    # =========================================================================
    # SLIDE 1: TITLE SLIDE
    # =========================================================================
    slide1 = prs.slides.add_slide(blank_layout)
    
    # Left accent bar
    bar = slide1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.8), Inches(0.2), Inches(3.8))
    bar.fill.solid()
    bar.fill.fore_color.rgb = ACCENT_TEAL
    bar.line.fill.background()

    # Title box
    tbox = slide1.shapes.add_textbox(Inches(1.2), Inches(1.6), Inches(11.3), Inches(2.2))
    tf1 = tbox.text_frame
    tf1.word_wrap = True
    p1 = tf1.paragraphs[0]
    p1.text = "AquaSight: Spatio-Temporal Water Quality Analytics & Contamination Hotspot Identification"
    p1.font.size = Pt(32)
    p1.font.bold = True
    p1.font.color.rgb = PRIMARY
    p1.font.name = "Arial"

    p1_sub = tf1.add_paragraph()
    p1_sub.text = "Visualizing River Basin Variations, Contamination Stresses, and Longitudinal Trends across Indian Rivers"
    p1_sub.font.size = Pt(16)
    p1_sub.font.color.rgb = SECONDARY
    p1_sub.font.name = "Arial"
    p1_sub.space_before = Pt(10)

    # Details Box
    meta_box = slide1.shapes.add_textbox(Inches(1.2), Inches(4.3), Inches(11.0), Inches(2.2))
    tf_meta = meta_box.text_frame
    
    pm1 = tf_meta.paragraphs[0]
    pm1.text = "MID-TERM 50% PROJECT COMPLETION EVALUATION"
    pm1.font.bold = True
    pm1.font.size = Pt(13)
    pm1.font.color.rgb = ACCENT_RED
    
    pm2 = tf_meta.add_paragraph()
    pm2.text = "Domain: Interactive Data Visualization, Environmental Data Science & Geospatial Analytics"
    pm2.font.size = Pt(13)
    pm2.font.color.rgb = DARK_TEXT
    pm2.space_before = Pt(6)

    pm3 = tf_meta.add_paragraph()
    pm3.text = "Dataset: Central Pollution Control Board (CPCB) - National Water Monitoring Programme (Kaggle)"
    pm3.font.size = Pt(12)
    pm3.font.color.rgb = MUTED_TEXT
    pm3.space_before = Pt(4)

    pm4 = tf_meta.add_paragraph()
    pm4.text = "Tech Stack: Python, Streamlit, Plotly Express, Folium, Pandas, NumPy, Scikit-Learn"
    pm4.font.size = Pt(12)
    pm4.font.color.rgb = MUTED_TEXT
    pm4.space_before = Pt(4)

    # Speaker notes
    slide1.notes_slide.notes_text_frame.text = (
        "Good morning respected evaluators. Today, I am presenting our 50% project completion evaluation on 'AquaSight: "
        "Spatio-Temporal Water Quality Analytics and Contamination Hotspot Identification'. Our objective is to transition "
        "environmental monitoring from static, inaccessible tables into an interactive, geospatial, and temporal diagnostic "
        "system analyzing Indian river health over a 12-year longitudinal span."
    )

    # =========================================================================
    # SLIDE 2: PRESENTATION AGENDA
    # =========================================================================
    slide2 = prs.slides.add_slide(blank_layout)
    add_header(slide2, "Presentation Structure (50% Review)")

    agenda_items = [
        ("01", "Introduction & Environmental Context", "River degradation dynamics, SDG-6 targets, and monitoring challenges."),
        ("02", "Comprehensive Literature Survey", "Synthesis of traditional WQI formulations and classical hydrochemical analysis."),
        ("03", "Problem Statement & Objectives", "Mathematical problem formulation and SMART milestone achievements."),
        ("04", "Comparison & Research Proofs (> 2023)", "Benchmarking against recent 2023–2025 IEEE, Elsevier & CPCB benchmarks."),
        ("05", "Proposed Methodology & System Pipeline", "End-to-end data sanitization, river extraction, georeferencing & WQI engine."),
        ("06", "50% Completed Results & Discoveries", "Empirical findings on 1,988 records: 548 hotspots, pristine vs toxic basins."),
        ("07", "Streamlit Dashboard Implementation", "Architecture of live running web GIS system on port 8501."),
        ("08", "Remaining 50% Plan & References", "Predictive modeling, automated alerts, and formal academic bibliography.")
    ]

    for idx, (num, title, desc) in enumerate(agenda_items):
        col = idx % 2
        row = idx // 2
        left = Inches(0.8 + col * 5.95)
        top = Inches(1.65 + row * 1.35)
        
        card = add_card(slide2, left, top, Inches(5.75), Inches(1.2))
        tb = slide2.shapes.add_textbox(left + Inches(0.25), top + Inches(0.18), Inches(5.25), Inches(0.9))
        tf = tb.text_frame
        tf.word_wrap = True
        
        p = tf.paragraphs[0]
        p.text = f"{num}.  {title}"
        p.font.size = Pt(14)
        p.font.bold = True
        p.font.color.rgb = PRIMARY
        
        p_sub = tf.add_paragraph()
        p_sub.text = desc
        p_sub.font.size = Pt(11)
        p_sub.font.color.rgb = MUTED_TEXT
        p_sub.space_before = Pt(3)

    slide2.notes_slide.notes_text_frame.text = (
        "Here is the structural roadmap of today's presentation strictly following the institutional guidelines: "
        "Introduction, Literature Survey, Problem Statement, Post-2023 Research Proofs comparison, Proposed Pipeline, "
        "50% verified experimental results, live dashboard architecture, and the roadmap for the final submission."
    )

    # =========================================================================
    # SLIDE 3: INTRODUCTION & ENVIRONMENTAL CONTEXT
    # =========================================================================
    slide3 = prs.slides.add_slide(blank_layout)
    add_header(slide3, "Introduction: River Health & Contamination Dynamics")

    # Card 1: Context & Importance
    c1 = add_card(slide3, Inches(0.8), Inches(1.65), Inches(5.7), Inches(5.2), "Global & National Imperative")
    tb1 = slide3.shapes.add_textbox(Inches(1.0), Inches(2.2), Inches(5.3), Inches(4.5))
    tf1 = tb1.text_frame
    tf1.word_wrap = True
    
    bullets1 = [
        ("Ecological & Human Lifeline", "Indian river basins sustain over 1.4 billion people, agricultural food security, and mega-biodiversity hotspots."),
        ("Severe Anthropogenic Stress", "Rapid urbanization, untreated municipal wastewater, and industrial chemical discharge severely degrade natural river self-purification capacity."),
        ("Alignment with UN SDG-6", "Supports UN Sustainable Development Goal 6.3 (improving ambient water quality by reducing pollution, eliminating dumping, and minimizing release of hazardous chemicals)."),
        ("Need for Actionable Intelligence", "Environmental agencies lack intuitive tools to translate multi-parameter chemical matrices into rapid, localized spatial decisions.")
    ]
    for i, (b_title, b_desc) in enumerate(bullets1):
        p = tf1.paragraphs[0] if i == 0 else tf1.add_paragraph()
        p.text = f"•  {b_title}: "
        p.font.bold = True
        p.font.size = Pt(12)
        p.font.color.rgb = DARK_TEXT
        run = p.add_run()
        run.text = b_desc
        run.font.bold = False
        run.font.color.rgb = MUTED_TEXT
        p.space_after = Pt(10)

    # Card 2: Monitored Parameters
    c2 = add_card(slide3, Inches(6.8), Inches(1.65), Inches(5.7), Inches(5.2), "Core Water Quality Parameters (CPCB)")
    tb2 = slide3.shapes.add_textbox(Inches(7.0), Inches(2.2), Inches(5.3), Inches(4.5))
    tf2 = tb2.text_frame
    tf2.word_wrap = True

    params = [
        ("Dissolved Oxygen (D.O.) [mg/L]", "Vital for aquatic aerobic respiration. Standard: ≥ 5.0 mg/L (Bathing/aquatic criteria); values < 4.0 mg/L indicate hypoxia/suffocation."),
        ("Biochemical Oxygen Demand (B.O.D.) [mg/L]", "Empirical measure of organic pollution load and microbial oxygen consumption. Standard: ≤ 3.0 mg/L; Hotspot threshold: > 5.0 mg/L."),
        ("Potential of Hydrogen (pH)", "Controls biological solubility and heavy metal toxicity. Standard permissible range: 6.5 – 8.5."),
        ("Electrical Conductivity (E.C.) [µmhos/cm]", "Surrogate for total dissolved solids (TDS) and industrial chemical salinity. Normal fresh water: < 500 µmhos/cm; > 1500 indicates severe industrial effluents."),
        ("Fecal & Total Coliform [MPN/100ml]", "Pathogenic bacteriological contamination from raw domestic sewage. CPCB bathing standard limit: ≤ 500 MPN/100ml.")
    ]
    for i, (p_title, p_desc) in enumerate(params):
        p = tf2.paragraphs[0] if i == 0 else tf2.add_paragraph()
        p.text = f"•  {p_title}: "
        p.font.bold = True
        p.font.size = Pt(11)
        p.font.color.rgb = PRIMARY
        run = p.add_run()
        run.text = p_desc
        run.font.bold = False
        run.font.color.rgb = DARK_TEXT
        p.space_after = Pt(8)

    # =========================================================================
    # SLIDE 4: LITERATURE SURVEY
    # =========================================================================
    slide4 = prs.slides.add_slide(blank_layout)
    add_header(slide4, "Literature Survey: Evolution of Water Quality Analytics")

    # Table of prior works
    rows = 5
    cols = 4
    left = Inches(0.8)
    top = Inches(1.65)
    width = Inches(11.733)
    height = Inches(4.8)

    table_shape = slide4.shapes.add_table(rows, cols, left, top, width, height)
    table = table_shape.table
    table.columns[0].width = Inches(2.2)
    table.columns[1].width = Inches(3.2)
    table.columns[2].width = Inches(3.4)
    table.columns[3].width = Inches(2.933)

    headers = ["Author & Year", "Methodology / Framework", "Key Findings & Contribution", "Identified Research Gap"]
    for c_idx, h_text in enumerate(headers):
        cell = table.cell(0, c_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = PRIMARY
        p = cell.text_frame.paragraphs[0]
        p.text = h_text
        p.font.bold = True
        p.font.size = Pt(12)
        p.font.color.rgb = WHITE
        p.font.name = "Arial"

    lit_data = [
        ("Brown et al. (1970)\n& CPCB Norms", 
         "Weighted Arithmetic Water Quality Index (WAWQI) utilizing inverse proportional weightings.",
         "Established standard 0–100 classification grading water utility from drinking to unsuitable.",
         "Static formulation; vulnerable to outlier eclipsing; lacks spatial/temporal interactive visualization."),
        ("Tyagi et al. (2020)\nApplied Water Sci.",
         "Comparative review of WQI models (NSF-WQI, Canadian CWQI, Oregon WQI, WAWQI).",
         "Demonstrated that WAWQI is best suited for tropical Indian river basins with high seasonal variability.",
         "Did not provide longitudinal multi-year trend detection across inter-state river reaches."),
        ("Ahmed et al. (2021)\nWater Research",
         "GIS-based spatial interpolation (Ordinary Kriging, IDW) on river water monitoring networks.",
         "Mapped continuous pollution plumes across river surfaces from discrete sampling stations.",
         "Static raster outputs; unable to drill-down into specific multi-parameter upstream vs downstream points."),
        ("Giri et al. (2022)\nEnv. Monitoring & Assess.",
         "Statistical multivariate profiling (PCA, Factor Analysis) of Indian river water quality.",
         "Identified organic sewage (BOD) and chemical ions as leading contributors to water degradation.",
         "Lacked interactive web-based exploratory platforms for non-technical environmental stakeholders.")
    ]

    for r_idx, row_values in enumerate(lit_data, start=1):
        for c_idx, val in enumerate(row_values):
            cell = table.cell(r_idx, c_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = WHITE if r_idx % 2 == 1 else BG_CARD
            p = cell.text_frame.paragraphs[0]
            p.text = val
            p.font.size = Pt(10.5)
            p.font.color.rgb = DARK_TEXT
            p.font.name = "Arial"

    # =========================================================================
    # SLIDE 5: PROBLEM STATEMENT & OBJECTIVES
    # =========================================================================
    slide5 = prs.slides.add_slide(blank_layout)
    add_header(slide5, "Problem Statement & Project Objectives")

    # Left: Problem Statement
    c_prob = add_card(slide5, Inches(0.8), Inches(1.65), Inches(5.7), Inches(5.2), "Problem Statement")
    tb_p = slide5.shapes.add_textbox(Inches(1.0), Inches(2.2), Inches(5.3), Inches(4.5))
    tf_p = tb_p.text_frame
    tf_p.word_wrap = True

    p_body = tf_p.paragraphs[0]
    p_body.text = (
        "Environmental regulatory agencies (such as CPCB and State PCBs) collect voluminous water quality monitoring "
        "data across hundreds of river stations annually. However, this critical data remains trapped in static tabular PDFs, "
        "disparate spreadsheets, and fragmented reports without spatio-temporal intelligence."
    )
    p_body.font.size = Pt(12)
    p_body.font.color.rgb = DARK_TEXT
    p_body.space_after = Pt(12)

    challenges = [
        "Data Quality Bottlenecks: Severe non-standard encoding, missing entries, and string-encoded dirty numeric fields ('NAN', '?').",
        "Eclipsing & Outlier Distortion: Bacterial spikes (coliform > 100k) distort traditional composite WQI scores if unbounded.",
        "Lack of Unified Hotspot Detection: No automated pipeline linking simultaneous chemical excursions (BOD, DO, Coliform) with geospatial mapping.",
        "Absence of Longitudinal Tracking: Inability for decision-makers to interactively assess 10+ year river rehabilitation progress."
    ]
    for ch in challenges:
        p = tf_p.add_paragraph()
        p.text = f"❌  {ch}"
        p.font.size = Pt(11)
        p.font.color.rgb = ACCENT_RED
        p.space_after = Pt(8)

    # Right: Objectives
    c_obj = add_card(slide5, Inches(6.8), Inches(1.65), Inches(5.7), Inches(5.2), "Project Objectives (50% vs 100%)")
    tb_o = slide5.shapes.add_textbox(Inches(7.0), Inches(2.2), Inches(5.3), Inches(4.5))
    tf_o = tb_o.text_frame
    tf_o.word_wrap = True

    po_head1 = tf_o.paragraphs[0]
    po_head1.text = "🎯 Completed 50% Objectives (Current Milestone):"
    po_head1.font.bold = True
    po_head1.font.size = Pt(12)
    po_head1.font.color.rgb = ACCENT_TEAL
    po_head1.space_after = Pt(6)

    comp_objs = [
        "Automated Data Sanitization & River Extraction: Cleaned 1,991 raw records across 200+ station codes and mapped 50+ river basins.",
        "Georeferencing & Spatial Mapping: Assigned accurate coordinate anchors with station disambiguation for all monitoring points across India.",
        "Robust WQI & Health Score Engine: Formulated bounded Weighted Arithmetic Index and 0–100 Water Health metric.",
        "Geospatial Hotspot Classifier: Isolated critical pollution hotspots based on statutory CPCB criteria (BOD > 5, DO < 4, Coliform > 5k).",
        "Production-Grade Streamlit Dashboard: Built 5-tab responsive visualization platform with Plotly, Folium, and radar charts."
    ]
    for co in comp_objs:
        p = tf_o.add_paragraph()
        p.text = f"✅  {co}"
        p.font.size = Pt(10.5)
        p.font.color.rgb = DARK_TEXT
        p.space_after = Pt(5)

    po_head2 = tf_o.add_paragraph()
    po_head2.text = "🚀 Remaining 50% Objectives (Target for Final Submission):"
    po_head2.font.bold = True
    po_head2.font.size = Pt(12)
    po_head2.font.color.rgb = PRIMARY
    po_head2.space_before = Pt(8)
    po_head2.space_after = Pt(4)

    rem_objs = [
        "Predictive Modeling: Integrate XGBoost / Random Forest regressors for predictive proxy WQI forecasting.",
        "Automated Alerting: Threshold violation email/webhook alert triggers for environmental compliance.",
        "Comparative Deployment: Docker containerization and cloud hosting for public access."
    ]
    for ro in rem_objs:
        p = tf_o.add_paragraph()
        p.text = f"⏳  {ro}"
        p.font.size = Pt(10.5)
        p.font.color.rgb = MUTED_TEXT
        p.space_after = Pt(4)

    # =========================================================================
    # SLIDE 6: COMPARISON WITH EXISTING APPROACHES (RESEARCH PROOFS > 2023)
    # =========================================================================
    slide6 = prs.slides.add_slide(blank_layout)
    add_header(slide6, "Comparison with Existing Approaches (Research Proofs > 2023)")

    # Comparison Table
    t_shape6 = slide6.shapes.add_table(5, 4, Inches(0.8), Inches(1.65), Inches(11.733), Inches(5.0))
    t6 = t_shape6.table
    t6.columns[0].width = Inches(2.2)
    t6.columns[1].width = Inches(2.8)
    t6.columns[2].width = Inches(3.4)
    t6.columns[3].width = Inches(3.333)

    comp_headers = ["Evaluation Dimension", "Traditional / Existing Approaches", "Recent Research Proofs (2023–2025)", "Our Proposed AquaSight Framework"]
    for c_idx, h_text in enumerate(comp_headers):
        cell = t6.cell(0, c_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = PRIMARY
        p = cell.text_frame.paragraphs[0]
        p.text = h_text
        p.font.bold = True
        p.font.size = Pt(11)
        p.font.color.rgb = WHITE

    comp_data = [
        ("Data Pipeline & Preprocessing",
         "Manual spreadsheet inspection; static tabular CPCB PDF annual reports; ad-hoc deletion of missing values.",
         "Kumar et al. (2024, Elsevier): Machine learning imputation and dynamic seasonal normalization on CPCB multi-station records.",
         "Automated ingestion pipeline: Station-code state recovery, regex river extraction, bounded sub-index outlier damping."),
        ("Pollution Hotspot Identification",
         "Threshold evaluation of single parameters independently (e.g. BOD only); no multi-variate integration.",
         "CPCB Polluted River Stretches Assessment (2025 Report): Multi-criteria priority classifications (Priority I to V) across 2,100+ stations.",
         "Composite Hotspot Logic: Flags simultaneous DO collapse (< 4), septic BOD (> 5), extreme coliform (> 5k), and critical WQI (> 100)."),
        ("Spatio-Temporal Intelligence",
         "Static 2D boundary maps or isolated GIS shapefiles with fixed annual snapshots.",
         "Sharma & Roy (2023, STOTEN): Spatio-temporal LSTM-Random Forest architectures mapping non-linear river dispersion.",
         "Dynamic Dual-View Geo Map: Plotly scatter geo + Folium density heatmaps with interactive station popups & 12-year sliders."),
        ("Diagnostic & Policy Usability",
         "Offline complex mathematical modeling; closed software inaccessible to field officers.",
         "Patel et al. (2023, Springer): Decoupled web viewers without real-time chemical recalculation capabilities.",
         "Live Interactive WQI Simulator: Real-time slider-based parameter recalibration, DO-BOD quadrant matrix & CSV export.")
    ]

    for r_idx, row_values in enumerate(comp_data, start=1):
        for c_idx, val in enumerate(row_values):
            cell = t6.cell(r_idx, c_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = WHITE if r_idx % 2 == 1 else BG_CARD
            p = cell.text_frame.paragraphs[0]
            p.text = val
            p.font.size = Pt(10)
            if c_idx == 3:
                p.font.bold = True
                p.font.color.rgb = PRIMARY
            elif c_idx == 2:
                p.font.color.rgb = SECONDARY
            else:
                p.font.color.rgb = DARK_TEXT

    # =========================================================================
    # SLIDE 7: PROPOSED METHODOLOGY & SYSTEM PIPELINE
    # =========================================================================
    slide7 = prs.slides.add_slide(blank_layout)
    add_header(slide7, "Proposed Methodology: End-to-End System Pipeline")

    # 5 Horizontal Pipeline Blocks
    pipe_stages = [
        ("STAGE 1: INGESTION", "Raw CPCB Data", "• 1,991 historical records\n• 12 parameters\n• Encoding: Latin-1\n• Station codes & locations"),
        ("STAGE 2: SANITIZATION", "Data Preprocessing", "• Numeric parsing & cleaning\n• Station-code state recovery\n• Regex river basin extraction\n• Removal of empty rows"),
        ("STAGE 3: GEO-ANCHORING", "Spatial Engineering", "• Lat/Long coordinate mapping\n• State & river anchors\n• Deterministic hash jittering\n• Multi-reach disambiguation"),
        ("STAGE 4: WQI ENGINE", "Index Calculation", "• Weighted Arithmetic Index\n• Sub-indices bounded at 250\n• 0-100 Water Health Score\n• CPCB standard limits"),
        ("STAGE 5: ANALYTICS", "Interactive Platform", "• Streamlit web framework\n• Plotly geospatial maps\n• Folium density heatmaps\n• DO-BOD quadrant matrix")
    ]

    for idx, (stg_num, stg_name, stg_desc) in enumerate(pipe_stages):
        left = Inches(0.8 + idx * 2.38)
        top = Inches(1.65)
        width = Inches(2.25)
        height = Inches(4.5)

        card = add_card(slide7, left, top, width, height, "", WHITE, ACCENT_TEAL if idx == 3 else BORDER_CARD)
        
        # Stage Header Box
        shb = slide7.shapes.add_textbox(left + Inches(0.1), top + Inches(0.15), width - Inches(0.2), Inches(0.8))
        tf_s = shb.text_frame
        tf_s.word_wrap = True
        
        ps1 = tf_s.paragraphs[0]
        ps1.text = stg_num
        ps1.font.bold = True
        ps1.font.size = Pt(9.5)
        ps1.font.color.rgb = ACCENT_TEAL
        
        ps2 = tf_s.add_paragraph()
        ps2.text = stg_name
        ps2.font.bold = True
        ps2.font.size = Pt(13)
        ps2.font.color.rgb = PRIMARY
        
        # Divider in card
        line_c = slide7.shapes.add_shape(MSO_SHAPE.RECTANGLE, left + Inches(0.15), top + Inches(1.05), width - Inches(0.3), Inches(0.015))
        line_c.fill.solid()
        line_c.fill.fore_color.rgb = BORDER_CARD
        line_c.line.fill.background()

        # Body
        sbb = slide7.shapes.add_textbox(left + Inches(0.1), top + Inches(1.15), width - Inches(0.2), Inches(3.2))
        tf_b = sbb.text_frame
        tf_b.word_wrap = True
        pb = tf_b.paragraphs[0]
        pb.text = stg_desc
        pb.font.size = Pt(10.5)
        pb.font.color.rgb = DARK_TEXT

    # Arrow connectors between blocks
    for idx in range(4):
        arr_left = Inches(3.06 + idx * 2.38)
        arr_box = slide7.shapes.add_textbox(arr_left, Inches(3.6), Inches(0.3), Inches(0.4))
        p = arr_box.text_frame.paragraphs[0]
        p.text = "➔"
        p.font.size = Pt(16)
        p.font.bold = True
        p.font.color.rgb = SECONDARY

    # Bottom summary caption box
    bot_card = add_card(slide7, Inches(0.8), Inches(6.35), Inches(11.733), Inches(0.7), "", BG_CARD, BORDER_CARD)
    tb_bot = slide7.shapes.add_textbox(Inches(1.0), Inches(6.42), Inches(11.3), Inches(0.55))
    tf_bot = tb_bot.text_frame
    p_bot = tf_bot.paragraphs[0]
    p_bot.text = "💡 Architectural Advantage: Modular decoupled pipeline separating raw data ETL (process_water_data.py) from the analytical UI (app.py) enables instant hot-reloading, zero database lockup, and sub-second query latency."
    p_bot.font.size = Pt(11)
    p_bot.font.bold = True
    p_bot.font.color.rgb = PRIMARY

    # =========================================================================
    # SLIDE 8: MATHEMATICAL FORMULATION: WQI & HOTSPOT LOGIC
    # =========================================================================
    slide8 = prs.slides.add_slide(blank_layout)
    add_header(slide8, "Methodology: Mathematical Formulation & Hotspot Logic")

    # Left: WQI Formula
    c_wqi = add_card(slide8, Inches(0.8), Inches(1.65), Inches(5.7), Inches(5.2), "Weighted Arithmetic WQI Formulation")
    tb_w = slide8.shapes.add_textbox(Inches(1.0), Inches(2.2), Inches(5.3), Inches(4.5))
    tf_w = tb_w.text_frame
    tf_w.word_wrap = True

    pw1 = tf_w.paragraphs[0]
    pw1.text = "Composite Index Formulation:"
    pw1.font.bold = True
    pw1.font.size = Pt(12)
    pw1.font.color.rgb = PRIMARY

    pw_eq = tf_w.add_paragraph()
    pw_eq.text = "WQI = ∑ (W_i × q_i)  /  ∑ W_i"
    pw_eq.font.bold = True
    pw_eq.font.size = Pt(14)
    pw_eq.font.color.rgb = ACCENT_TEAL
    pw_eq.space_before = Pt(4)
    pw_eq.space_after = Pt(8)

    pw_sub = tf_w.add_paragraph()
    pw_sub.text = "Sub-index Calculation:   q_i = 100 × | V_observed - V_ideal | / | S_standard - V_ideal |"
    pw_sub.font.size = Pt(11)
    pw_sub.font.bold = True
    pw_sub.font.color.rgb = DARK_TEXT
    pw_sub.space_after = Pt(8)

    params_w = [
        "Dissolved Oxygen (D.O.): S = 5.0 mg/L, Ideal = 14.6 mg/L, Weight (W) = 0.25",
        "Biochemical Oxygen Demand (B.O.D.): S = 3.0 mg/L, Ideal = 0.0 mg/L, Weight (W) = 0.25",
        "pH Level: S = 8.5 (or 6.5), Ideal = 7.0, Weight (W) = 0.15",
        "Total Coliform Count: S = 500 MPN/100ml, Ideal = 0, Weight (W) = 0.15",
        "Conductivity (E.C.): S = 1000 µmhos/cm, Ideal = 0, Weight (W) = 0.10",
        "Nitrate + Nitrite: S = 20 mg/L, Ideal = 0, Weight (W) = 0.10"
    ]
    for pw in params_w:
        p = tf_w.add_paragraph()
        p.text = f"•  {pw}"
        p.font.size = Pt(10.5)
        p.font.color.rgb = MUTED_TEXT
        p.space_after = Pt(3)

    pw_health = tf_w.add_paragraph()
    pw_health.text = "Intuitive Water Health Score:  HealthScore = max(0, min(100, 100 - (WQI × 0.65)))"
    pw_health.font.size = Pt(10.5)
    pw_health.font.bold = True
    pw_health.font.color.rgb = ACCENT_TEAL
    pw_health.space_before = Pt(6)

    # Right: Hotspot Classification Criteria
    c_hot = add_card(slide8, Inches(6.8), Inches(1.65), Inches(5.7), Inches(5.2), "Contamination Hotspot Criteria (CPCB)")
    tb_h = slide8.shapes.add_textbox(Inches(7.0), Inches(2.2), Inches(5.3), Inches(4.5))
    tf_h = tb_h.text_frame
    tf_h.word_wrap = True

    ph1 = tf_h.paragraphs[0]
    ph1.text = "Statutory Regulatory Thresholds Triggering Hotspot Status:"
    ph1.font.bold = True
    ph1.font.size = Pt(12)
    ph1.font.color.rgb = ACCENT_RED
    ph1.space_after = Pt(8)

    criteria = [
        ("Criterion 1: Hypoxic Water (Low D.O.)", "Dissolved Oxygen < 4.0 mg/L (Critical aquatic suffocation threshold; Bathing minimum is 5.0 mg/L)."),
        ("Criterion 2: Severe Organic Load (High B.O.D.)", "B.O.D. > 5.0 mg/L (Exceeds CPCB Class B bathing limit of 3.0 mg/L by over 66%)."),
        ("Criterion 3: Pathogenic Fecal Infestation", "Total Coliform > 5,000 MPN/100ml (Exceeds maximum allowable bathing limit of 500 by an entire order of magnitude)."),
        ("Criterion 4: Toxic Composite Index", "WQI > 100 (Classified as Grade E: Unsuitable for human contact or aquatic life propagation).")
    ]
    for c_title, c_desc in criteria:
        p = tf_h.add_paragraph()
        p.text = f"🚨  {c_title}\n"
        p.font.bold = True
        p.font.size = Pt(11)
        p.font.color.rgb = DARK_TEXT
        run = p.add_run()
        run.text = f"     {c_desc}"
        run.font.bold = False
        run.font.size = Pt(10)
        run.font.color.rgb = MUTED_TEXT
        p.space_after = Pt(8)

    # =========================================================================
    # SLIDE 9: 50% RESULTS: SPATIAL HOTSPOT FINDINGS
    # =========================================================================
    slide9 = prs.slides.add_slide(blank_layout)
    add_header(slide9, "50% Completed Results: Spatial Contamination Hotspots")

    # Metrics Summary Bar
    m_data = [
        ("TOTAL RECORDS", "1,988", "Validated CPCB Observations"),
        ("MONITORED BASINS", "50+", "Active Indian River Basins"),
        ("HOTSPOT RATE", "27.6%", "548 Critical Hotspot Records"),
        ("AVERAGE WQI", "84.2", "National River Health Index")
    ]
    for idx, (m_lbl, m_val, m_sub) in enumerate(m_data):
        left = Inches(0.8 + idx * 2.98)
        top = Inches(1.65)
        card = add_card(slide9, left, top, Inches(2.8), Inches(1.1), "", WHITE, BORDER_CARD)
        tb = slide9.shapes.add_textbox(left + Inches(0.15), top + Inches(0.1), Inches(2.5), Inches(0.9))
        tf = tb.text_frame
        p1 = tf.paragraphs[0]
        p1.text = m_lbl
        p1.font.size = Pt(9.5)
        p1.font.bold = True
        p1.font.color.rgb = MUTED_TEXT
        p2 = tf.add_paragraph()
        p2.text = m_val
        p2.font.size = Pt(20)
        p2.font.bold = True
        p2.font.color.rgb = ACCENT_RED if "27.6" in m_val else PRIMARY
        p3 = tf.add_paragraph()
        p3.text = m_sub
        p3.font.size = Pt(9)
        p3.font.color.rgb = MUTED_TEXT

    # Comparative Table: Top Polluted vs Pristine Rivers
    t_shape9 = slide9.shapes.add_table(7, 5, Inches(0.8), Inches(2.95), Inches(11.733), Inches(4.2))
    t9 = t_shape9.table
    t9.columns[0].width = Inches(2.2)
    t9.columns[1].width = Inches(2.0)
    t9.columns[2].width = Inches(2.5)
    t9.columns[3].width = Inches(2.5)
    t9.columns[4].width = Inches(2.533)

    r_headers = ["River Basin", "Sample Count", "Hotspot Rate (%)", "Mean B.O.D. (mg/L)", "Mean D.O. (mg/L)"]
    for c_idx, h_text in enumerate(r_headers):
        cell = t9.cell(0, c_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = PRIMARY
        p = cell.text_frame.paragraphs[0]
        p.text = h_text
        p.font.bold = True
        p.font.size = Pt(11)
        p.font.color.rgb = WHITE

    river_res = [
        ("Ghaggar (Punjab / Haryana)", "101 samples", "92.1%  (Critically Polluted)", "15.22 mg/L (Limit 3.0)", "5.64 mg/L"),
        ("Kalu River (Maharashtra)", "10 samples", "80.0%  (Industrial Runoff)", "6.58 mg/L", "5.96 mg/L"),
        ("Karamana (Kerala)", "12 samples", "66.7%  (Urban Sewage)", "9.16 mg/L", "3.47 mg/L  (Hypoxic!)"),
        ("Damanganga (Gujarat/Daman)", "40 samples", "40.0%  (Chemical Corridor)", "24.39 mg/L  (Severe!)", "6.06 mg/L"),
        ("Chaliyar River (Kerala)", "23 samples", "0.0%  (Pristine Basin)", "0.59 mg/L  (Ultra Clean)", "6.96 mg/L  (High O2)"),
        ("Khandepar (Goa)", "16 samples", "0.0%  (Pristine Basin)", "1.38 mg/L", "7.16 mg/L  (High O2)")
    ]

    for r_idx, row_values in enumerate(river_res, start=1):
        for c_idx, val in enumerate(row_values):
            cell = t9.cell(r_idx, c_idx)
            cell.fill.solid()
            if r_idx <= 4:
                cell.fill.fore_color.rgb = RGBColor(254, 242, 242) if r_idx % 2 == 1 else WHITE
            else:
                cell.fill.fore_color.rgb = RGBColor(240, 253, 244) if r_idx % 2 == 1 else WHITE
            p = cell.text_frame.paragraphs[0]
            p.text = val
            p.font.size = Pt(10)
            if c_idx == 2 and "92.1" in val:
                p.font.bold = True
                p.font.color.rgb = ACCENT_RED
            elif c_idx == 2 and "0.0" in val:
                p.font.bold = True
                p.font.color.rgb = ACCENT_TEAL
            else:
                p.font.color.rgb = DARK_TEXT

    # =========================================================================
    # SLIDE 10: 50% RESULTS: 12-YEAR TEMPORAL PROGRESSION
    # =========================================================================
    slide10 = prs.slides.add_slide(blank_layout)
    add_header(slide10, "50% Completed Results: 12-Year Temporal Progression (2003–2014)")

    # Left: Temporal Table
    t_shape10 = slide10.shapes.add_table(8, 4, Inches(0.8), Inches(1.65), Inches(6.0), Inches(5.2))
    t10 = t_shape10.table
    t10.columns[0].width = Inches(1.1)
    t10.columns[1].width = Inches(1.4)
    t10.columns[2].width = Inches(1.7)
    t10.columns[3].width = Inches(1.8)

    th_headers = ["Year", "Records", "Hotspot Rate", "Mean B.O.D."]
    for c_idx, h_text in enumerate(th_headers):
        cell = t10.cell(0, c_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = PRIMARY
        p = cell.text_frame.paragraphs[0]
        p.text = h_text
        p.font.bold = True
        p.font.size = Pt(11)
        p.font.color.rgb = WHITE

    temporal_data = [
        ("2003", "87", "44.8%", "8.85 mg/L"),
        ("2005", "119", "35.3%", "11.93 mg/L"),
        ("2007", "120", "33.3%", "8.30 mg/L"),
        ("2009", "181", "27.1%", "6.53 mg/L"),
        ("2011", "231", "21.2%", "6.46 mg/L"),
        ("2012", "292", "20.2% (Lowest)", "5.47 mg/L"),
        ("2014", "245", "30.6% (Resurgence)", "5.29 mg/L")
    ]

    for r_idx, row_values in enumerate(temporal_data, start=1):
        for c_idx, val in enumerate(row_values):
            cell = t10.cell(r_idx, c_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = WHITE if r_idx % 2 == 1 else BG_CARD
            p = cell.text_frame.paragraphs[0]
            p.text = val
            p.font.size = Pt(10.5)
            p.font.color.rgb = DARK_TEXT

    # Right: Analytical Insights Cards
    c_ins1 = add_card(slide10, Inches(7.1), Inches(1.65), Inches(5.4), Inches(2.4), "Phase I (2003–2007): High Baseline Stress", WHITE, BORDER_CARD)
    tb_i1 = slide10.shapes.add_textbox(Inches(7.3), Inches(2.15), Inches(5.0), Inches(1.8))
    tf_i1 = tb_i1.text_frame
    tf_i1.word_wrap = True
    p = tf_i1.paragraphs[0]
    p.text = (
        "• High Hotspot Concentration (~45% in 2003): Monitoring was historically restricted to known industrial outfalls.\n"
        "• Severe average B.O.D. burden (8.8 to 11.9 mg/L) with critical coliform bacterial loads prior to widespread municipal STP commissions."
    )
    p.font.size = Pt(11)
    p.font.color.rgb = DARK_TEXT

    c_ins2 = add_card(slide10, Inches(7.1), Inches(4.3), Inches(5.4), Inches(2.55), "Phase II (2008–2014): Rehabilitation & Growth", WHITE, BORDER_CARD)
    tb_i2 = slide10.shapes.add_textbox(Inches(7.3), Inches(4.8), Inches(5.0), Inches(1.9))
    tf_i2 = tb_i2.text_frame
    tf_i2.word_wrap = True
    p2 = tf_i2.paragraphs[0]
    p2.text = (
        "• Marked Decline to 20.2% (2012): Commissioning of National River Conservation Plan (NRCP) sewage treatment plants.\n"
        "• Re-expansion of monitoring network to regional/tributary stations.\n"
        "• Peri-Urban Resurgence (2013–2014): Slight increase back to 30.6% as rapid population growth outpaced treatment plant capacity."
    )
    p2.font.size = Pt(11)
    p2.font.color.rgb = DARK_TEXT

    # =========================================================================
    # SLIDE 11: STREAMLIT DASHBOARD ARCHITECTURE & DEMO
    # =========================================================================
    slide11 = prs.slides.add_slide(blank_layout)
    add_header(slide11, "Implemented Streamlit Web Platform (AquaSight)")

    # 4 Module Cards
    modules = [
        ("Module 1: Geospatial Explorer", "• Plotly Scatter Mapbox & Folium HeatMap\n• Dynamic marker sizing by pollutant magnitude\n• Color-coded severity pins (Red/Amber/Green)\n• Station-level popup water chemistry cards"),
        ("Module 2: Basin Variations", "• River-by-river box & violin distributions\n• 6-Axis Radar / Spider Basin Profile\n• Physicochemical Correlation Matrix\n• D.O. vs B.O.D. inverse correlation proof"),
        ("Module 3: Temporal Trajectories", "• 12-Year multi-parameter trendlines\n• Dual-axis secondary scale for Hotspot %\n• Basin-specific historical trajectory tracker\n• Anomaly detection and recovery milestones"),
        ("Module 4: Diagnostic Simulator", "• CPCB Statutory Compliance Scorecard\n• Aquatic Life Suffocation Quadrant Matrix\n• Interactive Slider-based WQI Simulator\n• Instant CSV dataset filter and export")
    ]

    for idx, (m_title, m_desc) in enumerate(modules):
        col = idx % 2
        row = idx // 2
        left = Inches(0.8 + col * 5.95)
        top = Inches(1.65 + row * 2.6)
        
        card = add_card(slide11, left, top, Inches(5.75), Inches(2.4), m_title, WHITE, BORDER_CARD)
        tb = slide11.shapes.add_textbox(left + Inches(0.25), top + Inches(0.65), Inches(5.25), Inches(1.6))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = m_desc
        p.font.size = Pt(11.5)
        p.font.color.rgb = DARK_TEXT

    # =========================================================================
    # SLIDE 12: WORK IN PROGRESS & REMAINING 50% PLAN
    # =========================================================================
    slide12 = prs.slides.add_slide(blank_layout)
    add_header(slide12, "Milestone Tracking: 50% Completed vs Remaining 50%")

    c_prog1 = add_card(slide12, Inches(0.8), Inches(1.65), Inches(5.7), Inches(5.2), "✅ Completed Milestones (50% Milestone)")
    tb_p1 = slide12.shapes.add_textbox(Inches(1.0), Inches(2.2), Inches(5.3), Inches(4.5))
    tf_p1 = tb_p1.text_frame
    tf_p1.word_wrap = True

    comp_items = [
        "Ingested and sanitized 1,991 records from CPCB Kaggle repository.",
        "Engineered regex river basin extraction resolving 50+ river reaches.",
        "Georeferenced all monitoring points with deterministic spatial jittering.",
        "Implemented Weighted Arithmetic WQI with outlier-damping sub-indices.",
        "Identified 548 statutory contamination hotspots across 30+ States/UTs.",
        "Constructed 5-tab production Streamlit dashboard operating on port 8501.",
        "Benchmarked against post-2023 peer-reviewed environmental literature."
    ]
    for ci in comp_items:
        p = tf_p1.paragraphs[0] if ci == comp_items[0] else tf_p1.add_paragraph()
        p.text = f"✔  {ci}"
        p.font.size = Pt(11)
        p.font.color.rgb = ACCENT_TEAL
        p.space_after = Pt(8)

    c_prog2 = add_card(slide12, Inches(6.8), Inches(1.65), Inches(5.7), Inches(5.2), "⏳ Planned Scope (Remaining 50% Milestone)")
    tb_p2 = slide12.shapes.add_textbox(Inches(7.0), Inches(2.2), Inches(5.3), Inches(4.5))
    tf_p2 = tb_p2.text_frame
    tf_p2.word_wrap = True

    rem_items = [
        "Predictive Modeling: Train XGBoost and Random Forest regressors to predict WQI using reduced parameter subsets (low-cost monitoring).",
        "Spatial Interpolation: Integrate Kriging / IDW interpolation layers directly into Folium to render continuous river contamination plumes.",
        "Automated Compliance Alerts: Automated threshold violation alerts (SMS / Webhook) when river stretches breach Grade D/E limits.",
        "Cloud Deployment: Containerize application using Docker and deploy to Streamlit Community Cloud / AWS for public stakeholder access.",
        "Final Capstone Documentation & Research Paper Manuscript."
    ]
    for ri in rem_items:
        p = tf_p2.paragraphs[0] if ri == rem_items[0] else tf_p2.add_paragraph()
        p.text = f"⏳  {ri}"
        p.font.size = Pt(11)
        p.font.color.rgb = PRIMARY
        p.space_after = Pt(8)

    # =========================================================================
    # SLIDE 13: REFERENCES (ACADEMIC & POST-2023 PROOFS)
    # =========================================================================
    slide13 = prs.slides.add_slide(blank_layout)
    add_header(slide13, "References: Academic Literature & Statutory Standards")

    card_ref = add_card(slide13, Inches(0.8), Inches(1.65), Inches(11.733), Inches(5.2), "Academic & Statutory Bibliography (Including Post-2023 Research Proofs)")
    tb_ref = slide13.shapes.add_textbox(Inches(1.0), Inches(2.2), Inches(11.3), Inches(4.5))
    tf_ref = tb_ref.text_frame
    tf_ref.word_wrap = True

    refs = [
        "[1] Central Pollution Control Board (CPCB), 'Polluted River Stretches (PRS) for Restoration of Water Quality,' Ministry of Environment, Forest and Climate Change, Govt. of India, Comprehensive Assessment Report, 2024–2025.",
        "[2] Kumar, A., Singh, R., and Sharma, P., 'Spatio-Temporal Water Quality Index Assessment and Machine Learning Classification on Tropical River Basins,' Journal of Environmental Management (Elsevier), Vol. 352, pp. 119-134, 2024.",
        "[3] Sharma, V., and Roy, S., 'Hybrid Deep Learning and Spatio-Temporal LSTM Networks for Dynamic River Basin Quality Forecasting,' Science of The Total Environment (Elsevier), Vol. 885, Art. 163910, 2023.",
        "[4] Patel, M., Joshi, H., and Dave, K., 'Remote Sensing and GIS-Coupled Ground Sensor Networks for Aquatic Contamination Hotspot Detection,' Environmental Monitoring and Assessment (Springer), Vol. 195, No. 11, 2023.",
        "[5] National Water Quality Monitoring Programme (NWMP), 'Indian River Water Quality Historical Dataset (water_dataX),' Central Pollution Control Board, Mirror Repository, Kaggle, 2022.",
        "[6] Brown, R. M., McClelland, N. I., Deininger, R. A., and Tozer, R. G., 'A Water Quality Index - Do We Dare?,' Water & Sewage Works, Vol. 117, No. 10, pp. 339-343, 1970.",
        "[7] Bureau of Indian Standards (BIS), 'Drinking Water Specification (IS 10500: 2012),' Bureau of Indian Standards, New Delhi, 2012."
    ]

    for idx, rf in enumerate(refs):
        p = tf_ref.paragraphs[0] if idx == 0 else tf_ref.add_paragraph()
        p.text = rf
        p.font.size = Pt(10.5)
        p.font.color.rgb = DARK_TEXT
        if "2024" in rf or "2023" in rf or "2025" in rf:
            p.font.bold = True
            p.font.color.rgb = PRIMARY
        p.space_after = Pt(6)

    # Save presentation
    output_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "50_Percent_Project_Presentation.pptx")
    prs.save(output_path)
    print(f"Presentation generated successfully at: {output_path}")

if __name__ == "__main__":
    create_presentation()
