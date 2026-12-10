# Aqua-Sight: National River Water Quality & Contamination Hotspot Analytics Platform

**Aqua-Sight** is an end-to-end environmental data engineering, machine learning, and geospatial analytics platform built on **Python**, **Streamlit**, **Plotly**, **Folium**, and **scikit-learn**. It audits and repairs Central Pollution Control Board (CPCB) India river monitoring data (`2003–2014`), computes a bounded Weighted Arithmetic Water Quality Index (**WAWQI**), benchmarks pollution hotspots across Indian river basins, evaluates predictive models, and generates statutory Section 33A directives.

---

## Key Verified Metrics (`1,988` Validated Observations)

| Metric | Value |
| :--- | :--- |
| **Raw -> Validated Records** | `1,991` raw rows -> `1,988` validated rows (`3` empty placeholders dropped; `21` columns) |
| **Coverage** | `439` unique station codes across `196` parsed river labels (`2003–2014`) |
| **State Recovery (`'NAN'` Fix)** | `741 / 761` `'NAN'` states repaired (`631` cross-year station matches + `110` keyword rules); `20` labeled `OTHER / INTER-STATE` |
| **National Mean WQI / Health Score** | Mean WQI **`77.70`** (median `71.30`, range `0.2–205.5`) · Mean Water Health Score **`49.58 / 100`** |
| **Statutory Hotspots** | **`548` Critical Hotspots (`27.57%`)** · `1,035` Moderately Stressed (`52.06%`) · `405` Clean (`20.37%`) |
| **Basin Contrast (`n >= 10`)** | Worst large basin: **Ghaggar** (`92.1%` hotspots, BOD `15.22 mg/L`) · Cleanest: **Chaliyar**, **Achenkoil**, **Khandepar** (`0.0%`) |
| **CPCB Class B Compliance** | Nitrate `99.7%` · pH `89.1%` · DO `88.2%` · BOD `68.6%` · Total Coliform `51.2%` |
| **ML Regression & Classification** | Random Forest Test **$R^2 = 0.8542$** (`MAE = 9.60`) · Zero-BOD Rapid RF **$R^2 = 0.7698$** · Hotspot Classifier **ROC-AUC `0.9618`** |
| **E2E Integrity Verification** | `test_system_e2e.py` passes **`4 / 4`** checks (`100% Healthy`) |

---

## Repository Structure

```text
├── data/
│   ├── water_dataX.csv                  # Raw CPCB India River archive (1,991 rows, 2003–2014)
│   ├── cleaned_water_quality.csv        # Validated, geocoded & WQI-scored dataset (1,988 rows, 21 cols)
│   ├── best_wqi_model.pkl               # Serialized RandomForestRegressor artifact
│   └── ml_model_artifacts.json          # Model benchmarks, feature importance & classifier metrics
├── process_water_data.py                # Ingestion, state recovery, regex cleaning, geocoding & bounded WQI
├── train_ml_models.py                   # 4-model ML benchmark, Zero-BOD rapid probe model & hotspot classifier
├── app.py                               # 6-tab interactive Streamlit Web GIS dashboard & Section 33A gateway
├── test_system_e2e.py                   # Automated 4-stage end-to-end verification suite
├── inspect_states_rivers.py             # Diagnostic audit script proving 631/761 cross-year state recovery
├── requirements.txt                     # Pinned Python dependencies
├── Dockerfile                           # Production container definition (Python 3.11-slim, port 8501)
├── docker-compose.yml                   # One-command container orchestration
└── README.md                            # Project documentation
```

---

## Dashboard Modules (`app.py`)

1. **Geospatial Hotspot Explorer**: Interactive Plotly scatter map & Folium heat/cluster density map with state hotspot rankings and top-10 critical stretches table.
2. **River & Location Variations**: Cross-basin BOD & Dissolved Oxygen box plots against CPCB limits (`BOD <= 3.0 mg/L`, `DO >= 5.0 mg/L`), 6-axis normalized Radar comparison, and Correlation Matrix (`DO vs. WQI r = -0.583`).
3. **Temporal Dynamics (`2003–2014`)**: 12-year longitudinal hotspot trajectory (`44.8%` in `2003` -> `20.2%` in `2012` -> `30.6%` in `2014`) with individual river drill-down.
4. **WQI Diagnostic & Standards**: CPCB Class B compliance scorecard, DO vs. BOD Aquatic Life Suffocation Matrix, and live interactive WQI Simulator.
5. **AI / ML Predictive Intelligence**: 4-algorithm regression comparison (`RF`, `GBR`, `SVR`, `Ridge`), MDI feature importance (`BOD = 70.43%`), Rapid Zero-BOD insights, and a live 6-slider Random Forest inference sandbox.
6. **Analyst Report & Data Export**: Executive findings, filtered CSV & PPTX downloads, and an automated **Section 33A Water Act (1974)** statutory show-cause notice generator.

---

## Methodology Highlights & Academic Transparency

- **Bounded Sub-Index (`q_i <= 250.0`)**: Raw records contain data-entry spikes (`pH max 67,115.0`, `Total Coliform max 511,090,873 MPN/100ml`). Capping every sub-index at `250.0` prevents extreme outliers from skewing basin comparisons while preserving raw anomalies in the cleaned file.
- **Basin-Level Geocoding**: Because the CPCB CSV omits coordinates, records are deterministically mapped using `135` river/town anchors (`±0.05°`) and `36` state/UT centroids (`±0.25°`) with MD5 offsets for basin-level spatial visualization (not surveyed GPS points).
- **Circularity Disclosure**: Because 5 of 6 ML inputs also feed the WAWQI formula, the full-feature Random Forest (`R² = 0.8542`) validates non-linear surrogate approximation, whereas the **Rapid Zero-BOD RF (`R² = 0.7698`)** demonstrates practical field screening without a 5-day laboratory BOD test.

---

## Quick Start

### Local Python Execution
```powershell
pip install -r requirements.txt
python process_water_data.py
python train_ml_models.py
python test_system_e2e.py
streamlit run app.py
```
Open **`http://localhost:8501`** in your browser.

### Docker Execution
```powershell
docker-compose up --build
```
