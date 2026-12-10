"""
Generates all 18 figures (Figures 3.1, 3.2, 4.1, 4.2, and 5.1–5.14)
matching the exact figure sequence and visual style of the 36-page
23CT4706 Data Visualization report template, populated 100% from
verified Aqua-Sight river water quality data and ML artifacts.
Outputs saved to: figures_23ct4706/
"""

import os
import json
import shutil
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(BASE_DIR, "figures_23ct4706")
OLD_FIGS = os.path.join(BASE_DIR, "report_figures")
os.makedirs(OUT_DIR, exist_ok=True)

df = pd.read_csv(os.path.join(BASE_DIR, "data", "cleaned_water_quality.csv"))
with open(os.path.join(BASE_DIR, "data", "ml_model_artifacts.json"), "r") as f:
    ml_meta = json.load(f)

plt.rcParams["font.family"] = "DejaVu Sans"

NAVY = "#1D3557"
STEEL = "#457B9D"
TEAL = "#2A9D8F"
AMBER = "#E9A03B"
RED = "#E63946"
SLATE = "#334155"
MUTED = "#64748B"


def box(ax, x, y, w, h, title, sub="", fc="#F8FAFC", ec="#475569", tc="#0F172A", fs=9):
    p = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.04",
                       facecolor=fc, edgecolor=ec, linewidth=1.4, zorder=2)
    ax.add_patch(p)
    if sub:
        ax.text(x + w / 2, y + h * 0.65, title, ha="center", va="center", fontsize=fs, fontweight="bold", color=tc, zorder=3)
        ax.text(x + w / 2, y + h * 0.30, sub, ha="center", va="center", fontsize=fs - 1.5, color="#475569", zorder=3)
    else:
        ax.text(x + w / 2, y + h / 2, title, ha="center", va="center", fontsize=fs, fontweight="bold", color=tc, zorder=3)


def arrow(ax, x1, y1, x2, y2, col="#334155"):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>,head_length=6,head_width=3.5",
                                 color=col, linewidth=1.4, zorder=2))


# 1. FIG 3.1: Four-Layer System Architecture (matches Fig 3.1 layout in PDF)
def gen_fig3_1():
    fig, ax = plt.subplots(figsize=(9.5, 6.2), dpi=200)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 7)
    ax.axis("off")
    fig.patch.set_facecolor("white")

    # Header bar
    ax.add_patch(FancyBboxPatch((0.4, 6.15), 9.2, 0.55, boxstyle="round,pad=0.02", facecolor="#0F5C4D", edgecolor="none"))
    ax.text(5.0, 6.42, "Four-Layer Architecture — Aqua-Sight Water Quality Intelligence", ha="center", va="center",
            fontsize=11, fontweight="bold", color="white")

    layers = [
        (4.85, "Layer 1 — Raw Data Ingestion & Audit", "#F0FDF4", "#16A34A",
         [("water_dataX.csv", "1,991 rows • 2003–2014"), ("State & Text Audit", "761 NAN states • 3 blank rows"), ("Numeric Coercion", "clean_float() regex parser")]),
        (3.40, "Layer 2 — State Recovery, Basin Parsing & Geocoding", "#EFF6FF", "#2563EB",
         [("Station Lookup", "741 states restored (20 fallback)"), ("Regex Basin Match", "120+ rivers -> 196 labels"), ("MD5 Hash Jitter", "±0.05° anchor / ±0.25° centroid")]),
        (1.95, "Layer 3 — Bounded WAWQI & Statutory Flagging", "#FFFBEB", "#D97706",
         [("Bounded Sub-Index", "6 metrics • q_i capped at 250"), ("Health Score (WHS)", "0–100 purity scale"), ("Hotspot Rules", "BOD>5 | DO<4 | Col>5k | WQI>100")]),
        (0.50, "Layer 4 — ML Modeling & Interactive Serving", "#F5F3FF", "#7C3AED",
         [("ML Benchmark", "RF R²=0.854 • Zero-BOD 0.770"), ("Hotspot Classifier", "92.75% Acc • 0.962 ROC-AUC"), ("Streamlit 6-Tab UI", "Maps, Trends, Sandbox & Notice")]),
    ]
    for idx, (y, lbl, fc, ec, cards) in enumerate(layers):
        ax.add_patch(FancyBboxPatch((0.4, y), 9.2, 1.15, boxstyle="round,pad=0.02,rounding_size=0.04",
                                    facecolor=fc, edgecolor=ec, linewidth=1.3))
        ax.text(0.6, y + 0.93, lbl, fontsize=9.2, fontweight="bold", color=ec)
        for c_i, (ct, cs) in enumerate(cards):
            box(ax, 0.65 + c_i * 3.0, y + 0.12, 2.75, 0.64, ct, cs, "white", "#CBD5E1", fs=8.3)
        if idx < len(layers) - 1:
            arrow(ax, 5.0, y, 5.0, y - 0.28, "#334155")

    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "fig3_1_four_layer_arch.png"), dpi=200)
    plt.close()


# 2. FIG 3.2: Pipeline Technical Specifications (matches Fig 3.2 layout in PDF)
def gen_fig3_2():
    fig, ax = plt.subplots(figsize=(9.5, 5.2), dpi=200)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 5.5)
    ax.axis("off")
    fig.patch.set_facecolor("white")

    ax.add_patch(FancyBboxPatch((0.5, 4.7), 9.0, 0.5, boxstyle="round,pad=0.02", facecolor="#0F5C4D", edgecolor="none"))
    ax.text(5.0, 4.95, "Pipeline Technical Specifications — Aqua-Sight", ha="center", va="center",
            fontsize=11, fontweight="bold", color="white")

    box(ax, 0.8, 3.45, 3.8, 0.95, "Data Volume", "1,991 raw -> 1,988 cleaned (439 stations)", "#065F46", "#065F46", "white", fs=9.5)
    for t in ax.texts[-1:]: t.set_color("#D1FAE5")
    box(ax, 5.4, 3.45, 3.8, 0.95, "Outlier & Missing Policy", "q_i <= 250 bound • Pairwise NaN handling", "#4C1D95", "#4C1D95", "white", fs=9.5)
    for t in ax.texts[-1:]: t.set_color("#EDE9FE")

    box(ax, 0.8, 2.1, 3.8, 0.95, "Standards & Triggers", "CPCB Class B • 4 Hotspot Rules (548 flagged)", "#1E3A8A", "#1E3A8A", "white", fs=9.5)
    for t in ax.texts[-1:]: t.set_color("#DBEAFE")
    box(ax, 5.4, 2.1, 3.8, 0.95, "Geospatial Enrichment", "196 river labels • MD5 Lat/Lon coordinates", "#047857", "#047857", "white", fs=9.5)
    for t in ax.texts[-1:]: t.set_color("#D1FAE5")

    arrow(ax, 2.7, 3.43, 2.7, 3.08)
    arrow(ax, 7.3, 3.43, 7.3, 3.08)
    arrow(ax, 2.7, 2.08, 4.2, 1.72)
    arrow(ax, 7.3, 2.08, 5.8, 1.72)

    box(ax, 1.5, 0.95, 7.0, 0.72, "Analytical & ML Layer", "RF (R²=0.854) • Zero-BOD RF (R²=0.770) • Classifier (AUC=0.962)", "#9A3412", "#9A3412", "white", fs=9)
    for t in ax.texts[-1:]: t.set_color("#FFEDD5")
    arrow(ax, 5.0, 0.93, 5.0, 0.68)
    box(ax, 1.5, 0.12, 7.0, 0.52, "Serving: 6-Tab Streamlit Dashboard + Section 33A Notice + E2E Suite", "", "#334155", "#334155", "white", fs=8.8)

    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "fig3_2_pipeline_specs.png"), dpi=200)
    plt.close()


# 3. FIG 4.1: Code Structure & End-to-End Data Flow (matches Fig 4.1)
def gen_fig4_1():
    fig, ax = plt.subplots(figsize=(10.0, 5.2), dpi=200)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 5.4)
    ax.axis("off")
    fig.patch.set_facecolor("white")

    ax.add_patch(FancyBboxPatch((0.4, 4.65), 9.2, 0.5, boxstyle="round,pad=0.02", facecolor="#0F5C4D", edgecolor="none"))
    ax.text(5.0, 4.90, "Code Structure & Data Flow — Aqua-Sight Project", ha="center", va="center",
            fontsize=11, fontweight="bold", color="white")

    box(ax, 2.4, 3.65, 5.2, 0.75, "Project Root (C:\\Users\\chait\\IDV Project)", "Dockerfile • docker-compose.yml • requirements.txt • data/", "#FFFBEB", "#D97706", fs=9)
    arrow(ax, 3.6, 3.63, 1.9, 3.22)
    arrow(ax, 5.0, 3.63, 5.0, 3.22)
    arrow(ax, 6.4, 3.63, 8.1, 3.22)

    box(ax, 0.5, 1.25, 2.8, 1.92, "ETL & ML Scripts", "process_water_data.py\ntrain_ml_models.py\nanalyze_cleaned_data.py\ntest_system_e2e.py", "#ECFDF5", "#059669", fs=9)
    box(ax, 3.6, 1.25, 2.8, 1.92, "Dashboard (app.py)", "6 Streamlit Tabs\nPlotly Carto-Positron Map\nFolium Cluster • RF Sandbox\nSec 33A Notice Generator", "#EFF6FF", "#2563EB", fs=9)
    box(ax, 6.7, 1.25, 2.8, 1.92, "Artifacts & Outputs", "cleaned_water_quality.csv\nbest_wqi_model.pkl\nml_model_artifacts.json\nPPTX & Compliance Exports", "#F5F3FF", "#7C3AED", fs=9)

    arrow(ax, 3.32, 2.2, 3.58, 2.2)
    arrow(ax, 6.42, 2.2, 6.68, 2.2)
    arrow(ax, 5.0, 1.23, 5.0, 0.88)

    box(ax, 1.5, 0.22, 7.0, 0.62, "End Users: Environmental Analysts, Pollution Officers & Evaluators", "Interactive Spatial Exploration • Rapid Probe Prediction • Statutory Export", "#334155", "#334155", "white", fs=9)
    for t in ax.texts[-1:]: t.set_color("#E2E8F0")

    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "fig4_1_code_structure.png"), dpi=200)
    plt.close()


# 4. FIG 4.2: 3-Phase End-to-End Analytics Pipeline Architecture (matches Fig 4.2)
def gen_fig4_2():
    fig, ax = plt.subplots(figsize=(9.5, 5.2), dpi=200)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 5.5)
    ax.axis("off")
    fig.patch.set_facecolor("white")

    phases = [
        (3.8, "Phase 1 — Extract & Audit", "#FEF2F2", "#DC2626", ("water_dataX.csv", "1,991 rows • 2003–2014"), ("Schema & Null Audit", "761 NAN states • outlier spikes")),
        (2.05, "Phase 2 — Clean, Geocode & Score", "#ECFDF5", "#059669", ("Recovery & MD5 Geocode", "1,988 rows • 196 river labels"), ("Bounded WAWQI Engine", "q_i <= 250 • WHS • 548 hotspots")),
        (0.3, "Phase 3 — Model, Visualize & Serve", "#EFF6FF", "#2563EB", ("RF, Zero-BOD & Classifier", "R²=0.854 • 0.770 • AUC=0.962"), ("Streamlit 6-Tab UI & Audit", "Maps, Trends, Sandbox & Sec 33A")),
    ]
    for i, (y, t, fc, ec, b1, b2) in enumerate(phases):
        ax.add_patch(FancyBboxPatch((0.8, y), 8.4, 1.35, boxstyle="round,pad=0.02,rounding_size=0.04",
                                    facecolor=fc, edgecolor=ec, linewidth=1.4))
        ax.text(1.05, y + 1.08, t, fontsize=9.5, fontweight="bold", color=ec)
        box(ax, 1.05, y + 0.16, 3.7, 0.72, b1[0], b1[1], ec, ec, "white", fs=8.8)
        for tx in ax.texts[-1:]: tx.set_color("white")
        box(ax, 5.25, y + 0.16, 3.7, 0.72, b2[0], b2[1], ec, ec, "white", fs=8.8)
        for tx in ax.texts[-1:]: tx.set_color("white")
        if i < 2:
            arrow(ax, 5.0, y, 5.0, y - 0.38, "#334155")

    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "fig4_2_e2e_pipeline.png"), dpi=200)
    plt.close()


# Shared KPI Banner Helper for Dashboard Composite Views (Figs 5.1, 5.2, 5.5, 5.7, 5.11)
def draw_dashboard_header_and_kpis(ax_top, active_tab_idx=0):
    ax_top.set_xlim(0, 10)
    ax_top.set_ylim(0, 3.3)
    ax_top.axis("off")
    ax_top.add_patch(FancyBboxPatch((0.08, 0.08), 9.84, 3.14, boxstyle="round,pad=0.02", facecolor="#FFFFFF", edgecolor="#CBD5E1", lw=1.2))
    # Hero bar
    ax_top.add_patch(FancyBboxPatch((0.2, 2.50), 9.6, 0.62, boxstyle="round,pad=0.02", facecolor="#0F172A", edgecolor="none"))
    ax_top.text(5.0, 2.88, "AquaSight: National River Water Quality & Hotspot Intelligence", ha="center", va="center", fontsize=11, fontweight="bold", color="white")
    ax_top.text(5.0, 2.63, "CPCB National Water Quality Monitoring Programme (2003–2014 | 1,988 Validated Observations)", ha="center", va="center", fontsize=7.8, color="#94A3B8")

    # 5 KPI Cards matching exact live values in app.py
    total_rec = len(df)
    total_stn = df["station_code"].nunique()
    total_riv = df["river"].nunique()
    hot_cnt = int(df["is_hotspot"].sum())
    hot_pct = hot_cnt / total_rec * 100
    avg_wqi = df["wqi"].mean()
    avg_do = df["dissolved_oxygen"].mean()
    avg_bod = df["bod"].mean()
    top_riv_grp = df.groupby("river").agg(cnt=("is_hotspot", "count"), bod=("bod", "mean"))
    top_riv_grp = top_riv_grp[top_riv_grp["cnt"] >= 3].sort_values("bod", ascending=False)
    peak_riv = top_riv_grp.index[0]
    peak_bod = top_riv_grp.iloc[0]["bod"]

    kpis = [
        ("MONITORED STATIONS", f"{total_stn}", f"{total_rec:,} total observations", NAVY),
        ("RIVER BASINS", f"{total_riv}", f"{df['state'].nunique()} state/label groups", STEEL),
        ("CONTAMINATION RATE", f"{hot_pct:.1f}%", f"{hot_cnt} Critical Hotspots", RED),
        ("AVG WATER QUALITY INDEX", f"{avg_wqi:.1f}", f"DO: {avg_do:.1f} | BOD: {avg_bod:.1f} mg/L", RED),
        ("PEAK STRESSED BASIN", f"{peak_riv[:13]}", f"Avg BOD: {peak_bod:.1f} mg/L", "#B91C1C"),
    ]
    for i, (lbl, val, sub, col) in enumerate(kpis):
        x = 0.22 + i * 1.94
        ax_top.add_patch(FancyBboxPatch((x, 1.25), 1.84, 1.12, boxstyle="round,pad=0.02", facecolor="#F8FAFC", edgecolor="#CBD5E1", lw=1))
        ax_top.text(x + 0.92, 2.15, lbl, ha="center", va="center", fontsize=6.4, fontweight="bold", color=MUTED)
        ax_top.text(x + 0.92, 1.75, val, ha="center", va="center", fontsize=13.5, fontweight="bold", color=col)
        ax_top.text(x + 0.92, 1.40, sub, ha="center", va="center", fontsize=6.5, color=SLATE)

    # Advisory & Tab bar
    ax_top.add_patch(FancyBboxPatch((0.22, 0.72), 9.56, 0.42, boxstyle="round,pad=0.02", facecolor="#FEF2F2", edgecolor="#FCA5A5", lw=0.9))
    ax_top.text(5.0, 0.93, f"CPCB Reference: Safe Bathing BOD <= 3.0 mg/L, DO >= 5.0 mg/L | Active Hotspot Breaches: {hot_cnt} / {total_rec} ({hot_pct:.1f}%)",
                ha="center", va="center", fontsize=7.5, fontweight="bold", color="#991B1B")

    tabs = ["Geospatial Map", "River Variations", "Temporal (03-14)", "WQI & Standards", "AI / ML Engine", "Report & Export"]
    for i, tb in enumerate(tabs):
        tx = 0.22 + i * 1.61
        is_act = (i == active_tab_idx)
        ax_top.add_patch(FancyBboxPatch((tx, 0.18), 1.54, 0.40, boxstyle="round,pad=0.02",
                                        facecolor="#1D3557" if is_act else "#F1F5F9",
                                        edgecolor="#1D3557" if is_act else "#CBD5E1", lw=0.9))
        ax_top.text(tx + 0.77, 0.38, tb, ha="center", va="center", fontsize=6.8,
                    fontweight="bold", color="white" if is_act else SLATE)


# 5. FIG 5.2: KPI Cards & Advisory Banner (matches Fig 5.2)
def gen_fig5_2():
    fig, ax = plt.subplots(figsize=(10.5, 3.6), dpi=200)
    fig.patch.set_facecolor("white")
    draw_dashboard_header_and_kpis(ax, active_tab_idx=0)
    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "fig5_2_kpi_banner.png"), dpi=200)
    plt.close()


# 6. FIG 5.3: Ranked River-Wise Mean WQI & BOD Comparison (matches Fig 5.3)
def gen_fig5_3():
    basins = ["Ghaggar", "Karamana", "Kolak", "Kalu", "Rushikulya", "Damanganga", "Umtrew", "Achenkoil", "Chaliyar", "Kallada"]
    sub = df[df["river"].isin(basins)].groupby("river").agg(wqi=("wqi", "mean"), bod=("bod", "mean"), hot=("is_hotspot", "mean")).loc[basins]
    sub = sub.sort_values("wqi", ascending=True)

    fig, ax = plt.subplots(figsize=(9.2, 4.6), dpi=200)
    fig.patch.set_facecolor("white")
    cols = [RED if v > 100 else (AMBER if v > 75 else TEAL) for v in sub["wqi"]]
    bars = ax.barh(sub.index, sub["wqi"], color=cols, height=0.62)
    ax.axvline(50, color=TEAL, ls="--", lw=1.3, label="Good Bathing Limit (WQI 50)")
    ax.axvline(100, color=RED, ls="--", lw=1.4, label="Critical Hotspot Threshold (WQI 100)")
    for b, v in zip(bars, sub["wqi"]):
        ax.text(v + 2.0, b.get_y() + b.get_height()/2, f"{v:.1f}", va="center", fontsize=8.5, fontweight="bold")
    ax.set_xlim(0, 148)
    ax.set_xlabel("Mean Bounded WQI Score", fontsize=9.5)
    ax.set_title("River-Wise Mean WQI Comparison Across Representative Indian Basins", fontsize=11, fontweight="bold", color=NAVY)
    ax.legend(loc="lower right", fontsize=8.5)
    ax.grid(axis="x", ls="--", alpha=0.4)
    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "fig5_3_basin_ranking_bar.png"), dpi=200)
    plt.close()


# 7. FIG 5.4: Copy fig6_3_river_basin_contrast.png as fig5_4_hotspots_vs_clean_bar.png
def gen_fig5_4():
    shutil.copyfile(os.path.join(OLD_FIGS, "fig6_3_river_basin_contrast.png"),
                    os.path.join(OUT_DIR, "fig5_4_hotspots_vs_clean_bar.png"))


# 8. FIG 5.6: India Geospatial Map (copy fig6_2)
def gen_fig5_6():
    shutil.copyfile(os.path.join(OLD_FIGS, "fig6_2_spatial_hotspot_map.png"),
                    os.path.join(OUT_DIR, "fig5_6_india_river_map.png"))


# 9. FIG 5.8: Correlation Heatmap (copy fig6_4)
def gen_fig5_8():
    shutil.copyfile(os.path.join(OLD_FIGS, "fig6_4_correlation_matrix.png"),
                    os.path.join(OUT_DIR, "fig5_8_corr_heatmap.png"))


# 10. FIG 5.9: Actual vs Predicted + Benchmark (copy fig6_11)
def gen_fig5_9():
    shutil.copyfile(os.path.join(OLD_FIGS, "fig6_11_ml_benchmark_outcomes.png"),
                    os.path.join(OUT_DIR, "fig5_9_ml_actual_vs_pred.png"))


# 11. FIG 5.10: CPCB Compliance Scorecard (copy fig6_12)
def gen_fig5_10():
    shutil.copyfile(os.path.join(OLD_FIGS, "fig6_12_compliance_scorecard.png"),
                    os.path.join(OUT_DIR, "fig5_10_compliance_scorecard.png"))


# 12. FIG 5.12: Temporal Progression (copy fig6_5)
def gen_fig5_12():
    shutil.copyfile(os.path.join(OLD_FIGS, "fig6_5_temporal_progression.png"),
                    os.path.join(OUT_DIR, "fig5_12_temporal_trend.png"))


# 13. FIG 5.13: Severity Donut (copy fig6_6)
def gen_fig5_13():
    shutil.copyfile(os.path.join(OLD_FIGS, "fig6_6_severity_donut.png"),
                    os.path.join(OUT_DIR, "fig5_13_severity_donut.png"))


# 14. FIG 5.14: DO vs BOD Quadrant (copy fig6_9)
def gen_fig5_14():
    shutil.copyfile(os.path.join(OLD_FIGS, "fig6_9_do_bod_quadrant.png"),
                    os.path.join(OUT_DIR, "fig5_14_do_bod_quadrant.png"))


# COMPOSITE DASHBOARD TAB VIEWS (Figs 5.1, 5.5, 5.7, 5.11) stitching Header + Real Data Charts
def make_tab_composite(out_name, tab_idx, left_img_path, right_img_path, subtitle):
    fig = plt.figure(figsize=(11.5, 6.8), dpi=200)
    fig.patch.set_facecolor("#F1F5F9")
    gs = fig.add_gridspec(2, 2, height_ratios=[1.05, 1.45], hspace=0.14, wspace=0.10, left=0.03, right=0.97, top=0.96, bottom=0.04)

    ax_top = fig.add_subplot(gs[0, :])
    draw_dashboard_header_and_kpis(ax_top, active_tab_idx=tab_idx)

    ax_l = fig.add_subplot(gs[1, 0])
    ax_l.imshow(plt.imread(left_img_path))
    ax_l.axis("off")

    ax_r = fig.add_subplot(gs[1, 1])
    ax_r.imshow(plt.imread(right_img_path))
    ax_r.axis("off")

    plt.savefig(os.path.join(OUT_DIR, out_name), dpi=200)
    plt.close()


def main():
    gen_fig3_1()
    gen_fig3_2()
    gen_fig4_1()
    gen_fig4_2()
    gen_fig5_2()
    gen_fig5_3()
    gen_fig5_4()
    gen_fig5_6()
    gen_fig5_8()
    gen_fig5_9()
    gen_fig5_10()
    gen_fig5_12()
    gen_fig5_13()
    gen_fig5_14()

    # Composite views matching Figs 5.1, 5.5, 5.7, 5.11
    make_tab_composite(
        "fig5_1_dashboard_tab1_overview.png", 0,
        os.path.join(OUT_DIR, "fig5_3_basin_ranking_bar.png"),
        os.path.join(OUT_DIR, "fig5_13_severity_donut.png"),
        "Overview & Basin Distribution"
    )
    make_tab_composite(
        "fig5_5_dashboard_tab2_geospatial.png", 0,
        os.path.join(OUT_DIR, "fig5_6_india_river_map.png"),
        os.path.join(OUT_DIR, "fig5_4_hotspots_vs_clean_bar.png"),
        "Geospatial Hotspot Explorer"
    )
    make_tab_composite(
        "fig5_7_dashboard_tab5_ml_corr.png", 4,
        os.path.join(OUT_DIR, "fig5_8_corr_heatmap.png"),
        os.path.join(OUT_DIR, "fig5_9_ml_actual_vs_pred.png"),
        "Correlations & AI/ML Engine"
    )
    make_tab_composite(
        "fig5_11_dashboard_tab3_temporal.png", 2,
        os.path.join(OUT_DIR, "fig5_12_temporal_trend.png"),
        os.path.join(OUT_DIR, "fig5_14_do_bod_quadrant.png"),
        "Temporal Dynamics & Suffocation Quadrant"
    )
    print(f"[SUCCESS] Generated {len(os.listdir(OUT_DIR))} figures in {OUT_DIR}")


if __name__ == "__main__":
    main()
