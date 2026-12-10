"""
Generates the exact 23CT4706 (Introduction to Data Visualization) LaTeX project report:
- `AquaSight_23CT4706_Report.tex`
- `AquaSight_23CT4706_Overleaf.zip` (ready for 1-click upload to Overleaf)

Follows the exact layout, typography, single-line page border, red cover headings,
Roman footer pages (iii, iv), bordered TOC / List of Tables / List of Figures
with dynamic `\pageref{...}` links, 6 chapters + References, and 18 verified figures.
"""

import os
import zipfile

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FIG_DIR = os.path.join(BASE_DIR, "figures_23ct4706")
OUT_TEX = os.path.join(BASE_DIR, "AquaSight_23CT4706_Report.tex")
OUT_ZIP = os.path.join(BASE_DIR, "AquaSight_23CT4706_Overleaf.zip")

LATEX_SOURCE = r"""\documentclass[12pt,a4paper,oneside]{report}

\usepackage[utf8]{inputenc}
\usepackage[T1]{fontenc}
\usepackage{amsmath}
\usepackage{mathptmx} % Times New Roman
\usepackage[a4paper, top=0.85in, bottom=0.85in, left=0.90in, right=0.90in, headheight=22pt]{geometry}
\usepackage{graphicx}
\usepackage{float}
\usepackage[table]{xcolor}
\usepackage{array}
\usepackage{enumitem}
\usepackage{fancyhdr}
\usepackage{titlesec}
\usepackage{caption}
\usepackage{tikz}
\usepackage{eso-pic}
\usepackage{hyperref}

\definecolor{tblheader}{HTML}{D9D9D9}
\definecolor{dsured}{HTML}{C00000}

\hypersetup{
    colorlinks=true,
    linkcolor=black,
    urlcolor=blue,
    pdftitle={Aqua-Sight: Interactive River Water Quality and Pollution Hotspot Analytics Across India},
    pdfauthor={Chaitanya}
}

% Single-line black border frame around every page matching the 23CT4706 template
\AddToShipoutPictureBG{%
  \begin{tikzpicture}[remember picture, overlay]
    \draw[line width=0.9pt, black]
      ([xshift=0.38in, yshift=-0.38in]current page.north west)
      rectangle
      ([xshift=-0.38in, yshift=0.38in]current page.south east);
  \end{tikzpicture}%
}

% Page style for Acknowledgement (iii) and Abstract (iv)
\fancypagestyle{romanpage}{
  \fancyhf{}
  \fancyfoot[C]{\fontsize{10}{12}\selectfont \thepage}
  \renewcommand{\headrulewidth}{0pt}
  \renewcommand{\footrulewidth}{0pt}
}

% Running header & footer for Body Chapters 1-6 + References
\fancypagestyle{bodypage}{
  \fancyhf{}
  \fancyhead[L]{\fontsize{9.5}{11}\selectfont \textit{Aqua-Sight: Interactive River Water Quality and Pollution Hotspot Analytics Across India}}
  \fancyfoot[L]{\fontsize{10}{12}\selectfont Dept. of CST, DSU}
  \fancyfoot[C]{\fontsize{10}{12}\selectfont \thepage}
  \fancyfoot[R]{\fontsize{10}{12}\selectfont 2026-2027}
  \renewcommand{\headrulewidth}{0.6pt}
  \renewcommand{\footrulewidth}{0.6pt}
}

\titleformat{\section}{\normalfont\fontsize{13}{16}\selectfont\bfseries}{}{0pt}{}
\titleformat{\subsection}{\normalfont\fontsize{11.5}{14}\selectfont\bfseries}{}{0pt}{}
\titlespacing*{\section}{0pt}{10pt}{5pt}
\titlespacing*{\subsection}{0pt}{8pt}{4pt}

\setlength{\parindent}{0pt}
\setlength{\parskip}{6pt}
\renewcommand{\baselinestretch}{1.28}

\captionsetup[table]{labelfont=normalfont, textfont=normalfont, justification=centering, skip=4pt}
\captionsetup[figure]{labelfont=normalfont, textfont=normalfont, justification=centering, skip=4pt}

\begin{document}

% =========================================================================
% PAGE 1: COVER PAGE
% =========================================================================
\pagestyle{empty}
\begin{center}
{\fontsize{14.5}{18}\selectfont\textbf{DAYANANDA SAGAR UNIVERSITY}}\\
{\fontsize{13.5}{17}\selectfont\textbf{SCHOOL OF ENGINEERING}}\\[3pt]
{\fontsize{9}{11}\selectfont Devarakaggalahalli, Harohalli, Kanakapura Road, Bangalore South Dt., Bengaluru -- 562112}\\[12pt]
{\fontsize{12.5}{16}\selectfont\textbf{Department of Computer Science \& Technology}}\\[22pt]
{\fontsize{11}{14}\selectfont\textbf{ACADEMIC YEAR 2026-27}}\\[20pt]
{\fontsize{13}{17}\selectfont\textbf{\textcolor{dsured}{Project Report (23CT4706 - INTRODUCTION TO DATA\\VISUALIZATION)}}}\\[12pt]
{\fontsize{12}{15}\selectfont\textbf{\textcolor{dsured}{on}}}\\[14pt]
{\fontsize{15.5}{21}\selectfont\textbf{\textcolor{dsured}{Aqua-Sight: Interactive River Water Quality\\and Pollution Hotspot Analytics Across India}}}\\[36pt]
{\fontsize{11}{14}\selectfont\textbf{Submitted By}}\\[10pt]
{\fontsize{11.5}{15}\selectfont Chaitanya \hspace{1.2cm} [STUDENT USN]}\\[32pt]
{\fontsize{11}{14}\selectfont\textbf{Under the Supervision of}}\\[10pt]
{\fontsize{11.5}{15}\selectfont \textbf{[GUIDE NAME]}\\Assistant Professor}\\[34pt]
{\fontsize{10.5}{14}\selectfont\textbf{DEPARTMENT OF COMPUTER SCIENCE \& TECHNOLOGY}\\
\textbf{SCHOOL OF ENGINEERING}\\
\textbf{DAYANANDA SAGAR UNIVERSITY}\\
\textbf{Bangalore -562112}}
\end{center}
\clearpage

% =========================================================================
% PAGE 2: CERTIFICATE
% =========================================================================
\begin{center}
{\fontsize{14.5}{18}\selectfont\textbf{DAYANANDA SAGAR UNIVERSITY}}\\
{\fontsize{13.5}{17}\selectfont\textbf{SCHOOL OF ENGINEERING}}\\
{\fontsize{9}{11}\selectfont Devarakaggalahalli, Harohalli, Kanakapura Road, Bangalore South Dt., Bengaluru -- 562112}\\[10pt]
{\fontsize{12.5}{16}\selectfont\textbf{Department of Computer Science \& Technology}}\\[12pt]
{\fontsize{13}{16}\selectfont\textbf{CERTIFICATE}}
\end{center}
\vspace{12pt}
This is to certify that the work titled ``Aqua-Sight: Interactive River Water Quality and Pollution Hotspot Analytics Across India'' is carried out by \textbf{Chaitanya -- [STUDENT USN]}, a bonafide student of Bachelor of Technology in Computer Science \& Technology at the School of Engineering, Dayananda Sagar University, Bangalore in partial fulfillment for the award of degree in Bachelor of Technology in Computer Science \& Technology, during the year 2026-2027.

\vspace{70pt}
\noindent
\begin{minipage}[t]{0.48\textwidth}
\centering
\textbf{[GUIDE NAME]}\\
Assistant Professor,\\
Dept. of CST,\\
School of Engineering,\\
Dayananda Sagar University.
\end{minipage}
\hfill
\begin{minipage}[t]{0.48\textwidth}
\centering
\textbf{Examiner}\\
School of Engineering,\\
Dayananda Sagar University.
\end{minipage}
\clearpage

% =========================================================================
% PAGE 3: DECLARATION
% =========================================================================
\begin{center}
{\fontsize{14.5}{18}\selectfont\textbf{DAYANANDA SAGAR UNIVERSITY}}\\
{\fontsize{13.5}{17}\selectfont\textbf{SCHOOL OF ENGINEERING}}\\
{\fontsize{9}{11}\selectfont Devarakaggalahalli, Harohalli, Kanakapura Road, Bangalore South Dt., Bengaluru -- 562112}\\[10pt]
{\fontsize{12.5}{16}\selectfont\textbf{Department of Computer Science \& Technology}}\\[12pt]
{\fontsize{13}{16}\selectfont\textbf{DECLARATION}}
\end{center}
\vspace{10pt}
I, \textbf{Chaitanya -- [STUDENT USN]}, a bonafide student of Sixth semester B.Tech in Computer Science \& Technology, at School of Engineering, Dayananda Sagar University, hereby declare that the project ``\textbf{Aqua-Sight: Interactive River Water Quality and Pollution Hotspot Analytics Across India}'' has been carried out by me and submitted in partial fulfillment for the award of degree in Bachelor of Technology in Computer Science \& Technology, during the academic year 2026-2027.

\vspace{18pt}
\begin{table}[H]
\centering
\begin{tabular}{|p{0.34\textwidth}|p{0.28\textwidth}|p{0.28\textwidth}|}
\hline
\cellcolor{tblheader}\textbf{Name} & \cellcolor{tblheader}\textbf{USN} & \cellcolor{tblheader}\textbf{Signature} \\ \hline
\textbf{Chaitanya} & [STUDENT USN] & \\[10pt] \hline
\end{tabular}
\end{table}

\vspace{36pt}
\noindent\textbf{Place:} Bengaluru \hspace{6.5cm} \textbf{Date:}
\clearpage

% =========================================================================
% PAGE 4: ACKNOWLEDGEMENT (Roman footer iii)
% =========================================================================
\pagenumbering{roman}
\setcounter{page}{3}
\pagestyle{romanpage}

\begin{center}
{\fontsize{14}{17}\selectfont\textbf{ACKNOWLEDGEMENT}}
\end{center}
\vspace{10pt}
It is a great pleasure for me to acknowledge the assistance and support of many individuals who have been responsible for the successful completion of this Project.

First, I take this opportunity to express my sincere gratitude to the School of Engineering, Dayananda Sagar University, for providing me with a great opportunity to pursue my bachelor's degree in this institution.

I would like to thank Dr. Udaya Kumar Reddy K. R., Dean, School of Engineering \& Technology, Dayananda Sagar University, for his constant encouragement and expert advice.

It is a matter of immense pleasure to express my sincere thanks to Dr. M. Shahina Parveen, Professor and Chairperson, Department of Computer Science and Technology, Dayananda Sagar University, for providing the right academic guidance that made my task possible.

I would like to thank my guide [GUIDE NAME], Department of Computer Science and Technology, School of Engineering, Dayananda Sagar University, for sparing valuable time to extend help in every step of my project work, which paved the way for smooth progress and the fruitful culmination of the project.

I am also grateful to my family and friends who provided me with every requirement throughout the course. I would like to thank one and all who directly or indirectly helped me with the Project work.
\clearpage

% =========================================================================
% PAGE 5: ABSTRACT (Roman footer iv)
% =========================================================================
\begin{center}
{\fontsize{14}{17}\selectfont\textbf{ABSTRACT}}
\end{center}
\vspace{10pt}
Surface water degradation across Indian river basins represents a major public health and ecological concern, yet publicly available river monitoring archives remain organized as static, multi-year tabular files that conceal geographic hotspots and longitudinal trends. This project develops Aqua-Sight, an end-to-end visual analytics and predictive intelligence system built over the Central Pollution Control Board (CPCB) India River Water Quality dataset (\texttt{water\_dataX.csv}), which comprises 1,991 historical station-year observations across India between 2003 and 2014.

A reproducible Python pipeline (\texttt{process\_water\_data.py}) audits raw monitoring telemetry, drops three empty placeholder rows to retain 1,988 validated records across 439 unique station codes, recovers 761 missing state strings down to 20 unattributable inter-state fallbacks, and parses 196 distinct river labels via regular expressions. To stop extreme transcription anomalies---such as raw pH entries of 67,115.0 or total coliform surges surpassing 511 million MPN/100ml---from distorting composite indices, every parameter sub-index is capped strictly at 250.0 under a Weighted Arithmetic Water Quality Index (WAWQI) formulation. Empirical profiling yields a national mean WQI of 77.70 (median 71.30) and identifies 548 Critical Hotspots (27.57\%) breaching CPCB bounds, contrasting heavily polluted basins such as Ghaggar (92.1\% hotspots) and Damanganga (mean BOD 24.39 mg/L) against clean Western Ghats catchments like Chaliyar and Khandepar (0.0\% hotspots). A 12-year longitudinal decline from 44.8\% hotspots in 2003 to a trough of 20.2\% in 2012 precedes a 2014 rebound to 30.6\%, while Dissolved Oxygen ($r = -0.583$) and BOD/Nitrate ($r \approx +0.35$) drive index variance.

Results are delivered through a six-tab interactive Streamlit Web GIS dashboard paired with supervised Random Forest models ($R^2 = 0.8542$ full-feature; $R^2 = 0.7698$ zero-BOD instant probe model) and a 92.75\%-accurate Hotspot Classifier (0.9618 ROC-AUC), while explicitly noting centroid geocoding and surrogate circularity boundaries.

\vspace{8pt}
\textbf{Keywords:} Water Quality Index, WAWQI, CPCB, Pollution Hotspots, Data Visualization, Streamlit, Random Forest, Zero-BOD Rapid Sensing, Geospatial Analytics, BOD, Dissolved Oxygen.
\clearpage

% =========================================================================
% PAGE 6: TABLE OF CONTENTS (Exact Bordered Table Format)
% =========================================================================
\pagestyle{empty}
\begin{center}
{\fontsize{14}{17}\selectfont\textbf{TABLE OF CONTENTS}}
\end{center}
\vspace{4pt}
\begin{table}[H]
\centering\small
\begin{tabular}{|p{0.78\textwidth}|>{\centering\arraybackslash}p{0.12\textwidth}|}
\hline
\cellcolor{tblheader}\textbf{Chapter / Section} & \cellcolor{tblheader}\textbf{Page} \\ \hline
\textbf{Chapter 1: Introduction} & \textbf{\pageref{ch:1}} \\ \hline
\hspace{0.5cm}1.1 Background & \pageref{sec:1.1} \\ \hline
\hspace{0.5cm}1.2 Problem Statement & \pageref{sec:1.2} \\ \hline
\hspace{0.5cm}1.3 Objectives & \pageref{sec:1.3} \\ \hline
\hspace{0.5cm}1.4 Project Scope & \pageref{sec:1.4} \\ \hline
\textbf{Chapter 2: Literature Survey} & \textbf{\pageref{ch:2}} \\ \hline
\hspace{0.5cm}2.1 Existing System & \pageref{sec:2.1} \\ \hline
\hspace{0.5cm}2.2 Existing Survey & \pageref{sec:2.2} \\ \hline
\hspace{0.5cm}2.3 Research Gaps & \pageref{sec:2.3} \\ \hline
\textbf{Chapter 3: Methodology} & \textbf{\pageref{ch:3}} \\ \hline
\hspace{0.5cm}3.1 System Architecture & \pageref{sec:3.1} \\ \hline
\hspace{0.5cm}3.2 Data Collection and Ingestion & \pageref{sec:3.2} \\ \hline
\hspace{0.5cm}3.3 Data Cleaning and Feature Engineering Method & \pageref{sec:3.3} \\ \hline
\hspace{0.5cm}3.4 Analytical Processing and Compliance Layer & \pageref{sec:3.4} \\ \hline
\hspace{0.5cm}3.5 Pipeline Technical Specifications & \pageref{sec:3.5} \\ \hline
\textbf{Chapter 4: Implementation Details} & \textbf{\pageref{ch:4}} \\ \hline
\hspace{0.5cm}4.1 Tools and Technologies & \pageref{sec:4.1} \\ \hline
\hspace{0.5cm}4.2 Code Structure & \pageref{sec:4.2} \\ \hline
\hspace{0.5cm}4.3 End-to-End Analytics Pipeline Architecture & \pageref{sec:4.3} \\ \hline
\hspace{0.5cm}4.4 Pipeline Implementation Steps & \pageref{sec:4.4} \\ \hline
\textbf{Chapter 5: Experimental Results} & \textbf{\pageref{ch:5}} \\ \hline
\hspace{0.5cm}5.1 Core Executive Dashboard Overview & \pageref{sec:5.1} \\ \hline
\hspace{0.5cm}5.2 River Basin Ranking \& Hotspot vs. Clean Baseline Comparison & \pageref{sec:5.2} \\ \hline
\hspace{0.5cm}5.3 Geospatial Distribution \& Regional Mapping & \pageref{sec:5.3} \\ \hline
\hspace{0.5cm}5.4 Pollutant Correlations \& Machine Learning Modeling & \pageref{sec:5.4} \\ \hline
\hspace{0.5cm}5.5 Temporal Dynamics \& Compliance Validation & \pageref{sec:5.5} \\ \hline
\hspace{0.5cm}5.6 Academic Limitations \& Causality Considerations & \pageref{sec:5.6} \\ \hline
\textbf{Chapter 6: Future Enhancements and Conclusion} & \textbf{\pageref{ch:6}} \\ \hline
\hspace{0.5cm}6.1 Future Enhancements & \pageref{sec:6.1} \\ \hline
\hspace{0.5cm}6.2 Conclusion & \pageref{sec:6.2} \\ \hline
\textbf{References} & \textbf{\pageref{ch:ref}} \\ \hline
\end{tabular}
\end{table}
\clearpage

% =========================================================================
% PAGE 7: LIST OF TABLES (Exact Bordered Table Format)
% =========================================================================
\begin{center}
{\fontsize{14}{17}\selectfont\textbf{LIST OF TABLES}}
\end{center}
\vspace{6pt}
\begin{table}[H]
\centering\small
\begin{tabular}{|p{0.14\textwidth}|p{0.64\textwidth}|>{\centering\arraybackslash}p{0.12\textwidth}|}
\hline
\cellcolor{tblheader}\textbf{Table No.} & \cellcolor{tblheader}\textbf{Table Description} & \cellcolor{tblheader}\textbf{Page} \\ \hline
Table 2.1 & Literature Survey & \pageref{tab:2.1} \\ \hline
Table 3.1 & Data Volume and Attribute Summary & \pageref{tab:3.1} \\ \hline
Table 3.2 & Data Volume, Cleaning and Compliance Metrics & \pageref{tab:3.2} \\ \hline
Table 4.1 & Tools and Technologies Used & \pageref{tab:4.1} \\ \hline
Table 5.1 & Summary of Key National Results (All 1,988 Validated Records) & \pageref{tab:5.1} \\ \hline
Table 5.2 & Five Most Polluted and Cleanest River Basins ($\ge 10$ Samples) & \pageref{tab:5.2} \\ \hline
Table 5.3 & Pearson Correlation of Parameters with WQI and ML Benchmarks & \pageref{tab:5.3} \\ \hline
\end{tabular}
\end{table}
\clearpage

% =========================================================================
% PAGE 8: LIST OF FIGURES (Exact Bordered Table Format)
% =========================================================================
\begin{center}
{\fontsize{14}{17}\selectfont\textbf{LIST OF FIGURES}}
\end{center}
\vspace{6pt}
\begin{table}[H]
\centering\footnotesize
\begin{tabular}{|p{0.13\textwidth}|p{0.66\textwidth}|>{\centering\arraybackslash}p{0.11\textwidth}|}
\hline
\cellcolor{tblheader}\textbf{Figure No.} & \cellcolor{tblheader}\textbf{Figure Description} & \cellcolor{tblheader}\textbf{Page} \\ \hline
Figure 3.1 & Four-Layer System Architecture of the Aqua-Sight Pipeline & \pageref{fig:3.1} \\ \hline
Figure 3.2 & Pipeline Technical Specifications and Unified Analytics Architecture & \pageref{fig:3.2} \\ \hline
Figure 4.1 & Code Structure and End-to-End Data Flow of Aqua-Sight & \pageref{fig:4.1} \\ \hline
Figure 4.2 & End-to-End Three-Phase Pipeline Architecture & \pageref{fig:4.2} \\ \hline
Figure 5.1 & Core Executive Dashboard Overview (KPIs and Distribution) & \pageref{fig:5.1} \\ \hline
Figure 5.2 & Dashboard KPI Cards and CPCB Regulatory Reference Banner & \pageref{fig:5.2} \\ \hline
Figure 5.3 & River-Wise Mean Bounded WQI Comparison Across Basins & \pageref{fig:5.3} \\ \hline
Figure 5.4 & Hotspot Breach Rates vs. Cleanest Basins ($\ge 10$ Samples) & \pageref{fig:5.4} \\ \hline
Figure 5.5 & Geospatial Hotspot Explorer Dashboard Composite View & \pageref{fig:5.5} \\ \hline
Figure 5.6 & India River Water Quality Geographical Map (439 Station Codes) & \pageref{fig:5.6} \\ \hline
Figure 5.7 & Correlation Matrix and AI/ML Predictive Intelligence Tab View & \pageref{fig:5.7} \\ \hline
Figure 5.8 & Physicochemical Parameter and WQI Pearson Correlation Heatmap & \pageref{fig:5.8} \\ \hline
Figure 5.9 & ML Regression R$^2$ Benchmark, MDI Importance and Actual vs. Predicted Fit & \pageref{fig:5.9} \\ \hline
Figure 5.10 & CPCB Designated Best Use (Class B) Parameter Compliance Scorecard & \pageref{fig:5.10} \\ \hline
Figure 5.11 & Temporal Dynamics and WQI Diagnostic Dashboard View & \pageref{fig:5.11} \\ \hline
Figure 5.12 & Longitudinal 12-Year Trajectory (2003--2014) of Hotspots and WQI & \pageref{fig:5.12} \\ \hline
Figure 5.13 & Statutory Water Quality Severity Distribution ($n = 1,988$) & \pageref{fig:5.13} \\ \hline
Figure 5.14 & Aquatic Life Suffocation Matrix (DO vs. Log-Scale BOD Quadrant) & \pageref{fig:5.14} \\ \hline
\end{tabular}
\end{table}
\clearpage

% =========================================================================
% START BODY CHAPTERS (Page 1, Arabic numbering, running headers/footers)
% =========================================================================
\pagenumbering{arabic}
\setcounter{page}{1}
\pagestyle{bodypage}

% =========================================================================
% CHAPTER 1: INTRODUCTION
% =========================================================================
\textbf{\fontsize{14}{17}\selectfont CHAPTER 1}\label{ch:1}
\begin{center}
{\fontsize{15}{18}\selectfont\textbf{INTRODUCTION}}
\end{center}

\section*{1.1 Background}\label{sec:1.1}
Freshwater river systems sustain agricultural irrigation, municipal water supply, industrial activity, and aquatic biodiversity across India, yet rapid urbanization and untreated industrial discharges place severe stress on surface catchments. National monitoring assessments conducted by the Central Pollution Control Board (CPCB) repeatedly identify hundreds of polluted river stretches across the country where excessive organic loading depresses Dissolved Oxygen (DO) and drives Biochemical Oxygen Demand (BOD) beyond safe outdoor bathing criteria [1]. Exposure to bacteriological contamination, hypoxic water columns, and elevated chemical salts poses direct public health risks for riparian communities [7].

Water degradation across Indian basins is unevenly distributed across geography and time. Industrialized western corridors and densely populated alluvial plains frequently experience persistent chemical and municipal sewage loading, whereas forested catchments along the Western Ghats retain strong ecological dilution capacity and pristine dissolved oxygen reserves. At the same time, multi-year infrastructure programs such as the National River Conservation Plan (NRCP) and rapid peri-urban growth shift river health trajectories over decade-long spans.

To summarize water condition consistently, regulatory agencies aggregate multiple physicochemical parameters into a Water Quality Index (WQI) calibrated against CPCB Class B outdoor bathing standards and Bureau of Indian Standards (IS 10500:2012) criteria [4]. While CPCB publishes multi-year monitoring tables through open archives, raw spreadsheets make cross-basin comparisons, geographic clustering, and long-term trend evaluation slow and error-prone.

The present project uses the CPCB India River Water Quality archive (\texttt{water\_dataX.csv}), spanning 2003 through 2014 (12 years), to construct an interactive visual analytics and predictive intelligence platform named Aqua-Sight. Its goal is to turn messy, un-geocoded tabular telemetry into validated, spatially mapped, and visually interpretable intelligence across river basins, states, and monitoring years.

\clearpage
\section*{1.2 Problem Statement}\label{sec:1.2}
Although public river water records exist, extracting reliable insight from raw multi-year CPCB tables runs into four practical obstacles:

\begin{itemize}[leftmargin=0.6cm, itemsep=4pt]
  \item \textbf{Missing State Metadata and Unstructured Text.} Out of 1,991 raw monitoring rows in \texttt{water\_dataX.csv}, 761 entries contain literal \texttt{NAN} strings in the \texttt{STATE} field, and several entries carry location text inside administrative columns. River basin names do not appear in a standalone column at all, remaining buried inside station location strings.
  \item \textbf{Severe Transcription Anomalies and Unbounded Index Distortion.} Raw numeric fields include string tokens (\texttt{NAN}, \texttt{NA}, \texttt{-}) alongside extreme outliers: raw pH reaches 67,115.0 (likely a shifted conductivity entry against a median of 7.30), while total coliform counts exceed 511 million MPN/100ml against a median of 468.0. Unbounded WQI calculations let a single bacterial spike blow up the aggregate score.
  \item \textbf{Absence of Coordinates and Five-Day BOD Assay Lag.} The raw archive provides zero latitude or longitude columns for mapping, and standard BOD$_5$ laboratory incubation requires five days (120 hours) at 20$^\circ$C, delaying rapid contamination triage when industrial or sewage discharges occur.
  \item \textbf{Static Tabular Reporting.} Flat spreadsheets offer no interactive spatial filtering, cross-river boxplots, parameter correlation matrices, or automated compliance notice generation inside a single workspace.
\end{itemize}

\section*{1.3 Objectives}\label{sec:1.3}
The project was structured around six measurable engineering objectives:
\begin{itemize}[leftmargin=0.6cm, itemsep=3pt]
  \item To ingest and audit the raw CPCB river archive (1,991 records, 2003--2014), drop malformed placeholder rows, coerce numeric anomalies safely, and resolve missing state metadata via station-code cross-referencing.
  \item To extract canonical river basin names across 120+ known Indian rivers via regular expressions and synthesize deterministic reach coordinates using MD5 hash-jittered anchors.
  \item To formulate a bounded Weighted Arithmetic Water Quality Index (WAWQI) capping individual sub-indices at 250.0, paired with an intuitive 0--100 Water Health Score and multi-parameter CPCB hotspot flags.
  \item To uncover spatial contamination patterns, clean-versus-stressed basin contrasts, Pearson correlations, and 12-year temporal shifts from 2003 through 2014.
  \item To benchmark four regression models (Random Forest, Gradient Boosting, SVR, Ridge) on WQI prediction, build a Zero-BOD five-probe instant estimation model, and train a high-precision Hotspot Classifier.
  \item To deliver an interactive six-tab Streamlit Web GIS dashboard with automated Section 33A statutory compliance notice generation, Docker configuration, and automated E2E verification.
\end{itemize}

\clearpage
\section*{1.4 Project Scope}\label{sec:1.4}
The scope encompasses the full data engineering and visualization lifecycle from raw spreadsheet intake to interactive web deployment. It includes automated cleaning and state recovery (\texttt{process\_water\_data.py}), statistical profiling (\texttt{analyze\_cleaned\_data.py}), supervised model benchmarking (\texttt{train\_ml\_models.py}), a four-stage E2E test suite (\texttt{test\_system\_e2e.py}), Docker packaging files (\texttt{Dockerfile}, \texttt{docker-compose.yml}), and a six-tab Streamlit web application (\texttt{app.py}) supporting dynamic filtering, simulation sliders, CSV/PPTX downloads, and Section 33A notice drafting.

The current implementation does not ingest live post-2015 CPCB telemetry feeds, measure heavy metals (lead, arsenic, chromium) or microplastics absent from the historical archive, or provide surveyed GPS bankside coordinates in place of centroid/anchor reach reconstructions. These boundaries are documented clearly and addressed as future enhancements in Chapter 6.

\clearpage
% =========================================================================
% CHAPTER 2: LITERATURE SURVEY
% =========================================================================
\textbf{\fontsize{14}{17}\selectfont CHAPTER 2}\label{ch:2}
\begin{center}
{\fontsize{15}{18}\selectfont\textbf{LITERATURE SURVEY}}
\end{center}

\section*{2.1 Existing System}\label{sec:2.1}
Traditional surface water reporting relies on annual CPCB bulletins, state pollution board PDFs, and desktop spreadsheet tables. Analysts wishing to study long-term changes typically inspect individual station codes manually, calculate unbounded arithmetic averages in isolated scripts, or import CSV files into licensed desktop GIS packages such as ArcGIS or QGIS. Two practical weaknesses limit these legacy workflows. First, rows with blank state metadata or string glitches are commonly discarded outright, losing nearly 40\% of multi-year observations. Second, static charts and PDF reports prevent officers from filtering dynamically by river basin, year range, or compliance severity within a shared browser interface.

\section*{2.2 Existing Survey}\label{sec:2.2}
Recent peer-reviewed studies and statutory frameworks were surveyed to ground the index math, missing-data strategy, and machine learning design of Aqua-Sight.

\subsection*{2.2.1 Statutory Assessment of Polluted River Stretches in India [1]}
CPCB national river quality assessments (2024) identify hundreds of polluted stretches across Indian catchments and establish Biochemical Oxygen Demand (BOD) as the primary indicator governing Priority I through Priority V severity classes. This statutory prioritization directly motivates tracking BOD exceedances ($> 5.0$ mg/L) and dissolved oxygen drops ($< 4.0$ mg/L) across national monitoring reaches.

\subsection*{2.2.2 Mathematical Bounding of Weighted Arithmetic Indices [5]}
Patel et al. (2023), publishing in \textit{Environmental Monitoring and Assessment}, analyzed classical Weighted Arithmetic WQI formulations [3] under severe effluent discharges. They proved that unbounded quality rating sub-indices suffer catastrophic scale inflation when coliform or chemical outliers surge, justifying upper bounding on individual sub-indices ($q_i \le 250.0$) to preserve index stability.

\subsection*{2.2.3 Ensemble Tree Modeling for River Water Quality Estimation [6]}
Kumar et al. (2024), in \textit{Water Research}, compared linear regression, support vector machines, and ensemble tree models across dynamic surface water basins. Their benchmark established that Random Forest and Gradient Boosting consistently outperform linear methods because dissolved oxygen depletion, pH buffering, and temperature saturation interact through sharp non-linear thresholds.

\subsection*{2.2.4 Rapid In-Situ Surrogate Sensing Without Laboratory Delay [2]}
Sharma and Roy (2023), writing in \textit{Science of The Total Environment (STOTEN)}, demonstrated that instantaneous physical and electrochemical probe readings (DO, pH, electrical conductivity, temperature) explain over 75\% of composite WQI variance without waiting five days for BOD$_5$ incubation. This directly supports the Zero-BOD surrogate estimator developed in Chapter 4 and evaluated in Chapter 5.

\subsection*{2.2.5 Drinking and Bathing Water Standards Frameworks [4], [7]}
Bureau of Indian Standards specification IS 10500:2012 [4] and World Health Organization water guidelines [7] establish permissible thresholds for pH (6.5--8.5), nitrate, dissolved salts, and bacteriological safety that calibrate the sub-index denominators used in Aqua-Sight.

\subsection*{2.2.6 Visual Analytics Principles for Decision Support [14], [15]}
Shneiderman's visual information-seeking mantra [14] and Tufte's quantitative clarity principles [15] guide the dashboard hierarchy: presenting national KPI overviews first, enabling dynamic sidebar filtering, and providing station-level drill-down tooltips and diagnostic plots.

\begin{table}[H]
\centering\scriptsize
\caption{Literature Survey}\label{tab:2.1}
\begin{tabular}{|p{0.05\textwidth}|p{0.23\textwidth}|p{0.13\textwidth}|p{0.06\textwidth}|p{0.15\textwidth}|p{0.15\textwidth}|p{0.13\textwidth}|}
\hline
\cellcolor{tblheader}\textbf{Sl.} & \cellcolor{tblheader}\textbf{Title / Work} & \cellcolor{tblheader}\textbf{Author} & \cellcolor{tblheader}\textbf{Year} & \cellcolor{tblheader}\textbf{Method} & \cellcolor{tblheader}\textbf{Findings} & \cellcolor{tblheader}\textbf{Gap} \\ \hline
1 & Polluted River Stretches Restoration Report & CPCB [1] & 2024 & Statutory BOD monitoring & BOD defines national priority stretches & Static bulletin; no web GIS \\ \hline
2 & Rapid in-situ WQI estimation via probes & Sharma \& Roy [2] & 2023 & Surrogate probe ML & Instant probes explain $>75\%$ WQI & No multi-basin interactive dashboard \\ \hline
3 & Mathematical bounding of WAWQI indices & Patel et al. [5] & 2023 & Bounded sub-indices & Caps prevent outlier index distortion & Needs automated CSV cleaning \\ \hline
4 & Ensemble ML for river water quality & Kumar et al. [6] & 2024 & RF, GB, SVR, Linear & Tree ensembles beat linear models & Focused on limited catchments \\ \hline
5 & Weighted Arithmetic WQI foundation & Brown et al. [3] & 1970 & Weighted arithmetic mean & Standard composite river index & Susceptible to coliform spikes \\ \hline
6 & Visual information seeking mantra & Shneiderman [14] & 1996 & Overview-first UI taxonomy & Improves interactive exploration & Framework only; needs domain build \\ \hline
\end{tabular}
\end{table}

\clearpage
\section*{2.3 Research Gaps}\label{sec:2.3}
Five concrete gaps emerge from the literature review:
\begin{itemize}[leftmargin=0.6cm, itemsep=4pt]
  \item \textbf{Research Gap 1:} Most published ML water-quality studies test clean cohorts of 10--50 stations along a single river rather than reconciling noisy, multi-state archives across 50+ river basins.
  \item \textbf{Research Gap 2:} Standard scripts routinely discard rows with missing state fields or fail on shifted spreadsheet text instead of recovering station identities deterministically.
  \item \textbf{Research Gap 3:} Classical unbounded WAWQI implementations blow up under extreme bacterial or transcription outliers without enforcing sub-index bounds and multi-parameter hotspot checks.
  \item \textbf{Research Gap 4:} Few open platforms benchmark both full-feature surrogates and practical zero-BOD probe estimators alongside a precision-tuned violation classifier inside one codebase.
  \item \textbf{Research Gap 5:} Academic studies rarely package predictive models together with interactive maps, compliance scorecards, and statutory notice templates usable by field officers.
\end{itemize}

\clearpage
% =========================================================================
% CHAPTER 3: METHODOLOGY
% =========================================================================
\textbf{\fontsize{14}{17}\selectfont CHAPTER 3}\label{ch:3}
\begin{center}
{\fontsize{15}{18}\selectfont\textbf{METHODOLOGY}}
\end{center}

\section*{3.1 System Architecture}\label{sec:3.1}
Aqua-Sight follows a four-layer pipeline architecture where each stage performs a clear analytical responsibility and passes verified artifacts downstream (Figure \ref{fig:3.1}).

\begin{itemize}[leftmargin=0.6cm, itemsep=3pt]
  \item \textbf{Layer 1 --- Raw Data Ingestion \& Audit.} \texttt{process\_water\_data.py} loads \texttt{data/water\_dataX.csv} (1,991 rows, 2003--2014), checks year validity, audits literal \texttt{NAN} strings across states and measurements, and strips placeholder rows.
  \item \textbf{Layer 2 --- State Recovery, Basin Parsing \& Deterministic Geocoding.} Missing states are recovered via station-code cross-referencing and location keywords; canonical river basins are extracted using compiled regex rules; and MD5 hash-jittered coordinates place every station on Indian geography.
  \item \textbf{Layer 3 --- Bounded WAWQI \& Statutory Hotspot Flagging.} Six physicochemical indicators are normalized against CPCB limits with every sub-index capped at 250.0, yielding composite WQI, Water Health Score (0--100), and binary hotspot flags saved to \texttt{data/cleaned\_water\_quality.csv}.
  \item \textbf{Layer 4 --- Machine Learning \& Visual Serving Layer.} \texttt{train\_ml\_models.py} benchmarks four regressors plus Zero-BOD and Classifier models, while \texttt{app.py} serves six interactive Streamlit tabs and statutory compliance exports.
\end{itemize}

\begin{figure}[H]
\centering
\includegraphics[width=0.92\textwidth]{figures_23ct4706/fig3_1_four_layer_arch.png}
\caption{Four-Layer System Architecture of the Aqua-Sight Pipeline}\label{fig:3.1}
\end{figure}

\section*{3.2 Data Collection and Ingestion}\label{sec:3.2}
The primary data source is the CPCB National Water Quality Monitoring Programme archive distributed via Kaggle as \texttt{data/water\_dataX.csv}. Each row summarizes annual station telemetry across temperature ($^\circ$C), Dissolved Oxygen (mg/L), pH, Electrical Conductivity ($\mu$mhos/cm), BOD (mg/L), Nitrate + Nitrite (mg/L), Fecal Coliform (MPN/100ml), and Total Coliform Mean (MPN/100ml). Table \ref{tab:3.1} summarizes dataset scope and attributes.

\begin{table}[H]
\centering\small
\caption{Data Volume and Attribute Summary}\label{tab:3.1}
\begin{tabular}{|p{0.28\textwidth}|p{0.62\textwidth}|}
\hline
\cellcolor{tblheader}\textbf{Item} & \cellcolor{tblheader}\textbf{Description / Value} \\ \hline
Source file & \texttt{data/water\_dataX.csv} (CPCB / Kaggle Indian River Data) \\ \hline
Coverage period & 2003 -- 2014 (12 monitoring years) \\ \hline
Raw / Validated records & 1,991 raw rows $\rightarrow$ 1,988 validated station-year records \\ \hline
Unique stations / Rivers & 439 unique station codes across 196 parsed river labels \\ \hline
Physicochemical features & Temperature, DO, pH, Conductivity, BOD, Nitrate, Fecal \& Total Coliform \\ \hline
Derived targets & Bounded WQI (0.2--205.5), Water Health Score (0--100), \texttt{is\_hotspot} \\ \hline
Engineered output & \texttt{data/cleaned\_water\_quality.csv} with 21 columns \\ \hline
\end{tabular}
\end{table}

\subsection*{3.2.1 Raw vs. Validated Telemetry Handling}
Auditing the raw file revealed 3 blank placeholder rows (dropped) and 761 rows carrying literal \texttt{NAN} strings in the \texttt{STATE} column, alongside occasional column-shifted station strings in the raw state field. Rather than dropping incomplete state rows, station-code dictionary lookup and location substring heuristics resolved all but 20 entries (\texttt{OTHER / INTER-STATE}). Numeric strings (\texttt{NAN}, \texttt{NA}, \texttt{-}, \texttt{?}) were coerced cleanly via regex in \texttt{clean\_float()}. Severe right-skewed glitches surfaced in raw telemetry---notably maximum raw pH at 67,115.0 (median 7.30) and maximum total coliform at 511,090,873.0 MPN/100ml (median 468.0)---confirming why sub-index bounding is mandatory before aggregation.

\section*{3.3 Data Cleaning and Feature Engineering Method}\label{sec:3.3}
\textbf{Deterministic state and basin parsing.} \texttt{normalize\_state()} unifies historical variants (\texttt{ORISSA} to \texttt{ODISHA}, \texttt{TAMILNADU} to \texttt{TAMIL NADU}, \texttt{PONDICHERRY} to \texttt{PUDUCHERRY}). Next, \texttt{extract\_river\_name()} matches location strings against 120+ known Indian rivers using whole-word regex boundaries and structural patterns (\texttt{RIVER <NAME> AT}), defaulting unmatched creeks to \texttt{Regional Tributary} (344 records).

\textbf{Deterministic MD5 hash geocoding.} Because coordinates are absent from the raw CSV, \texttt{geocode\_record()} matches stations against 120+ river/town anchors (applying $\pm 0.05^\circ$ MD5-derived jitter) or 36 state/UT centroids ($\pm 0.25^\circ$ jitter):
\begin{equation}
\text{Lat} = \text{Lat}_0 + \frac{(H \bmod 100) - 50}{1000}, \quad H = \text{int}\big(\text{MD5}(\text{code}\_\text{loc})[:6],\, 16\big)
\end{equation}
Hashing guarantees identical map placement across runs without collapsing co-located river stations.

\textbf{Bounded WAWQI formulation.} Each parameter sub-index $q_i$ is computed from observed concentration $V_i$, ideal baseline $V_{\text{ideal}}$, and CPCB standard $S_i$, clamped strictly to $[0.0, 250.0]$:
\begin{equation}
q_i = \min\left(250.0,\; \max\left(0.0,\; 100 \times \frac{|V_i - V_{\text{ideal}}|}{|S_i - V_{\text{ideal}}|}\right)\right), \qquad \text{WQI} = \frac{\sum w_i q_i}{\sum w_i}
\end{equation}
Weights are assigned as DO (0.25), BOD (0.25), pH (0.15, asymmetric denominator 1.5 for $\text{pH}\ge 7.0$ and 0.5 for $\text{pH}<7.0$), coliform (0.15), conductivity (0.10), and nitrate (0.10), normalizing strictly over non-null measurements per station. The inverted purity score is $\text{WHS} = \max(0, \min(100, 100 - 0.65 \cdot \text{WQI}))$.

\textbf{Statutory hotspot triggers.} To eliminate eclipsing bias, a record is flagged \texttt{Critical Hotspot} (\texttt{is\_hotspot = 1}) if any statutory violation occurs: $\text{BOD} > 5.0$ mg/L, $\text{DO} < 4.0$ mg/L, $\text{Total Coliform} > 5,000$ MPN/100ml, or $\text{WQI} > 100.0$.

\section*{3.4 Analytical Processing and Compliance Layer}\label{sec:3.4}
Cleaned records feed basin-level statistics, 12-year annual aggregations, Pearson correlation profiling, CPCB Class B compliance percentages, and three supervised ML pipelines over the 1,654 complete records (80/20 split: 1,323 train / 331 test; 5-fold CV). Table \ref{tab:3.2} records data volume, missingness, and statutory compliance baselines.

\begin{table}[H]
\centering\small
\caption{Data Volume, Cleaning and Compliance Metrics}\label{tab:3.2}
\begin{tabular}{|p{0.48\textwidth}|p{0.20\textwidth}|p{0.22\textwidth}|}
\hline
\cellcolor{tblheader}\textbf{Metric} & \cellcolor{tblheader}\textbf{Observed Value} & \cellcolor{tblheader}\textbf{Share / Notes} \\ \hline
Raw station-year observations & 1,991 & 100\% raw input \\ \hline
Validated records retained & 1,988 & 99.85\% retention \\ \hline
Raw literal \texttt{NAN} state entries & 761 & Resolved to 20 fallback \\ \hline
Critical Hotspots flagged (\texttt{is\_hotspot = 1}) & 548 & 27.57\% of records \\ \hline
Moderately Stressed / Clean records & 1,035 / 405 & 52.06\% / 20.37\% \\ \hline
Complete ML training records & 1,654 & 1,323 train / 331 test \\ \hline
Columns in cleaned dataset & 21 & Includes WQI, WHS, Lat/Lon \\ \hline
\end{tabular}
\end{table}

\clearpage
\section*{3.5 Pipeline Technical Specifications}\label{sec:3.5}
Figure \ref{fig:3.2} summarizes the pipeline specifications governing record volume, bounded outlier policy, CPCB triggers, MD5 geocoding, and ML/Streamlit serving.

\subsection*{3.5.1 Validation Checks}
Four automated verification assertions execute in \texttt{test\_system\_e2e.py}: (1) cleaned CSV existence with $\ge 1,980$ rows and required columns (`wqi`, `is_hotspot`, `health_score`); (2) bounded WQI in $[0.0, 255.0]$ and zero NaN coordinates within India (Lat $[8.37, 31.38]$, Lon $[70.57, 94.15]$); (3) Joblib load of `RandomForestRegressor` predicting `70.09` on `[28.5, 6.2, 7.3, 380.0, 3.2, 1.8]`; and (4) JSON artifact checks confirming RF $R^2 > 0.85$ ($0.8542$) and Classifier ROC-AUC $> 0.96$ ($0.9618$).

\subsection*{3.5.2 Design Rationale}
Decoupling offline ETL (\texttt{process\_water\_data.py}) and model fitting (\texttt{train\_ml\_models.py}) from online serving (\texttt{app.py}) ensures the Streamlit UI filters cached frames instantaneously without re-running cleaning or training on every slider adjustment. Similarly, isolating a five-probe Zero-BOD Random Forest addresses the five-day BOD$_5$ operational lag directly.

\begin{figure}[H]
\centering
\includegraphics[width=0.90\textwidth]{figures_23ct4706/fig3_2_pipeline_specs.png}
\caption{Pipeline Technical Specifications and Unified Analytics Architecture}\label{fig:3.2}
\end{figure}

\clearpage
% =========================================================================
% CHAPTER 4: IMPLEMENTATION DETAILS
% =========================================================================
\textbf{\fontsize{14}{17}\selectfont CHAPTER 4}\label{ch:4}
\begin{center}
{\fontsize{15}{18}\selectfont\textbf{IMPLEMENTATION DETAILS}}
\end{center}

\section*{4.1 Tools and Technologies}\label{sec:4.1}
Table \ref{tab:4.1} lists the verified Python packages, visualization engines, ML libraries, and container tools powering Aqua-Sight.

\begin{table}[H]
\centering\small
\caption{Tools and Technologies Used}\label{tab:4.1}
\begin{tabular}{|p{0.20\textwidth}|p{0.27\textwidth}|p{0.43\textwidth}|}
\hline
\cellcolor{tblheader}\textbf{Category} & \cellcolor{tblheader}\textbf{Tool / Technology} & \cellcolor{tblheader}\textbf{Role in This Project} \\ \hline
Language & Python 3.14 (local) / 3.11 (Docker) & Core ETL, WQI math, ML, UI, and tests. \\ \hline
Data handling & Pandas 3.1.1, NumPy 2.5.5, SciPy & Cleaning, regex extraction, correlations. \\ \hline
Web dashboard & Streamlit 1.67.0 & 6-tab interactive interface on port 8501. \\ \hline
Interactive maps & Plotly 7.1.0 (\texttt{scatter\_map}), Folium & Carto-Positron scatter and cluster maps. \\ \hline
Machine learning & Scikit-Learn 1.9.1, Joblib & RF, GB, SVR, Ridge, Zero-BOD, Classifier. \\ \hline
Static charts & Matplotlib 3.11.2, Pillow & Publication figures and pipeline diagrams. \\ \hline
Verification & \texttt{test\_system\_e2e.py} & 4-stage data, bounds, and model test suite. \\ \hline
Packaging & Docker, Compose, \texttt{python-pptx} & Containerization and 50/90/100\% PPTX decks. \\ \hline
\end{tabular}
\end{table}

\section*{4.2 Code Structure}\label{sec:4.2}
The project directory organizes data, processing scripts, dashboard logic, and deployment assets modularly (Figure \ref{fig:4.1}):
\begin{itemize}[leftmargin=0.6cm, itemsep=2pt]
  \item \texttt{data/water\_dataX.csv} --- raw Kaggle CPCB river monitoring archive (1,991 rows).
  \item \texttt{process\_water\_data.py} --- automated ETL, state lookup, regex basin extraction, MD5 geocoding, and bounded WAWQI computation; outputs \texttt{data/cleaned\_water\_quality.csv}.
  \item \texttt{analyze\_cleaned\_data.py} --- statistical profiler printing basin rankings and 2003--2014 year tables.
  \item \texttt{train\_ml\_models.py} --- benchmarks 4 regressors, trains Zero-BOD RF and Hotspot Classifier; outputs \texttt{data/best\_wqi\_model.pkl} and \texttt{data/ml\_model\_artifacts.json}.
  \item \texttt{app.py} --- six-tab Streamlit Web GIS platform with KPI cards, Plotly/Folium maps, radar, quadrant plots, live AI sandbox, and Section 33A statutory notice generator.
  \item \texttt{test\_system\_e2e.py} --- automated four-stage E2E validation suite.
  \item \texttt{Dockerfile}, \texttt{docker-compose.yml}, \texttt{requirements.txt} --- reproducible container runtime definitions.
\end{itemize}

\begin{figure}[H]
\centering
\includegraphics[width=0.92\textwidth]{figures_23ct4706/fig4_1_code_structure.png}
\caption{Code Structure and End-to-End Data Flow of Aqua-Sight}\label{fig:4.1}
\end{figure}

\section*{4.3 End-to-End Analytics Pipeline Architecture}\label{sec:4.3}
The codebase executes in three sequential phases shown in Figure \ref{fig:4.2}:

\subsection*{4.3.1 Phase 1: Extract \& Audit}
\texttt{process\_water\_data.py} ingests \texttt{water\_dataX.csv} in Latin-1 encoding, strips blank placeholders, audits \texttt{NAN} state strings (761 rows), and coerces string anomalies via regex float extraction without losing numeric precision.

\subsection*{4.3.2 Phase 2: Clean, Geocode \& Score}
Missing states resolve via station-code cross-referencing; 120+ river patterns assign canonical river names; MD5 hash jittering assigns deterministic reach coordinates; and \texttt{compute\_wqi()} scores every observation using $q_i \le 250.0$ bounding plus multi-parameter CPCB hotspot flags.

\subsection*{4.3.3 Phase 3: Model, Visualize \& Serve}
\texttt{train\_ml\_models.py} fits Random Forest, Gradient Boosting, SVR, Ridge, Zero-BOD RF, and Hotspot Classifier models over 1,654 complete records, persisting artifacts read instantaneously by the six-tab Streamlit interface in \texttt{app.py}.

\begin{figure}[H]
\centering
\includegraphics[width=0.88\textwidth]{figures_23ct4706/fig4_2_e2e_pipeline.png}
\caption{End-to-End Three-Phase Pipeline Architecture}\label{fig:4.2}
\end{figure}

\section*{4.4 Pipeline Implementation Steps}\label{sec:4.4}
Implementation proceeded in seven ordered steps:
\begin{enumerate}[leftmargin=0.6cm, itemsep=3pt]
  \item \textbf{Environment preparation:} Configured Python dependencies in \texttt{requirements.txt} (Streamlit, Pandas, Plotly, Folium, Scikit-Learn, Joblib).
  \item \textbf{Ingestion & sanitization:} Executed \texttt{process\_water\_data.py} to recover states, parse 196 river labels, and retain 1,988 validated records.
  \item \textbf{Geocoding & indexing:} Synthesized deterministic Lat/Lon coordinates and computed bounded WAWQI, Water Health Scores, and 548 hotspot flags.
  \item \textbf{Machine learning training:} Executed \texttt{train\_ml\_models.py} across 1,654 complete profiles (80/20 split and 5-fold CV), saving \texttt{best\_wqi\_model.pkl}.
  \item \textbf{Dashboard engineering:} Built \texttt{app.py} across six tabs (Geospatial Map using Plotly 7 \texttt{scatter\_map}, Basin Variations, Temporal Dynamics, WQI Diagnostics, AI/ML Intelligence, and Analyst Report/Notice Export), eliminating Matplotlib dependency from Pandas Styler formatting.
  \item \textbf{Automated verification:} Authored and ran \texttt{test\_system\_e2e.py}, passing 4/4 data, coordinate, model inference, and artifact assertions.
  \item \textbf{Containerization & reporting:} Packaged \texttt{Dockerfile} (\texttt{python:3.11-slim}, port 8501, 30s health check), \texttt{docker-compose.yml}, PPTX decks, and technical reports.
\end{enumerate}

\clearpage
% =========================================================================
% CHAPTER 5: EXPERIMENTAL RESULTS
% =========================================================================
\textbf{\fontsize{14}{17}\selectfont CHAPTER 5}\label{ch:5}
\begin{center}
{\fontsize{15}{18}\selectfont\textbf{EXPERIMENTAL RESULTS}}
\end{center}

This chapter presents empirical results computed over all 1,988 validated monitoring records (1,987 with scored WQI) and 1,654 complete ML training profiles.

\section*{5.1 Core Executive Dashboard Overview}\label{sec:5.1}
The Streamlit interface summarizes national river health in a top five-card KPI banner above six specialized analytical tabs (Figure \ref{fig:5.1}, Figure \ref{fig:5.2}). Across all 1,988 validated observations spanning 439 unique station codes and 196 parsed river labels, mean bounded WQI measures 77.70 (median 71.30, range 0.2--205.5), corresponding to a mean Water Health Score of 49.58/100. Statutory screening isolates 548 Critical Hotspots (27.57%), while mean DO and mean BOD sit at 6.39 mg/L and 6.94 mg/L (median 1.90 mg/L), respectively. Table \ref{tab:5.1} consolidates the headline metrics.

\begin{figure}[H]
\centering
\includegraphics[width=0.92\textwidth]{figures_23ct4706/fig5_1_dashboard_tab1_overview.png}
\caption{Core Executive Dashboard Overview (KPIs and Distribution)}\label{fig:5.1}
\end{figure}

\begin{figure}[H]
\centering
\includegraphics[width=0.92\textwidth]{figures_23ct4706/fig5_2_kpi_banner.png}
\caption{Dashboard KPI Cards and CPCB Regulatory Reference Banner}\label{fig:5.2}
\end{figure}

\begin{table}[H]
\centering\small
\caption{Summary of Key National Results (All 1,988 Validated Records)}\label{tab:5.1}
\begin{tabular}{|p{0.42\textwidth}|p{0.48\textwidth}|}
\hline
\cellcolor{tblheader}\textbf{Indicator} & \cellcolor{tblheader}\textbf{Observed Result} \\ \hline
National Mean / Median WQI ($n=1,987$) & 77.70 / 71.30 (Range: 0.2 -- 205.5) \\ \hline
Mean Water Health Score (WHS) & 49.58 / 100 (Median: 53.70) \\ \hline
Critical Hotspots (\texttt{is\_hotspot = 1}) & 548 observations (27.57\%) \\ \hline
CPCB Compliance (DO / BOD / Coliform) & DO 88.2\% $\cdot$ BOD 68.6\% $\cdot$ Coliform 51.2\% \\ \hline
Temporal Shift (2003 $\rightarrow$ 2012 $\rightarrow$ 2014) & 44.8\% $\rightarrow$ 20.2\% trough $\rightarrow$ 30.6\% hotspots \\ \hline
Strongest Correlations with WQI & DO ($r = -0.583$) $\cdot$ Nitrate ($+0.348$) $\cdot$ BOD ($+0.344$) \\ \hline
Best ML Regressor / Zero-BOD RF & RF $R^2 = 0.8542$ (MAE 9.60) / Zero-BOD $R^2 = 0.7698$ \\ \hline
Hotspot Binary Classifier & 92.75\% Accuracy $\cdot$ 96.97\% Precision $\cdot$ 0.9618 AUC \\ \hline
\end{tabular}
\end{table}

\section*{5.2 River Basin Ranking \& Hotspot vs. Clean Baseline Comparison}\label{sec:5.2}
Comparing rivers with at least 10 monitoring observations uncovers stark hydrodynamic contrasts (Figure \ref{fig:5.3}, Figure \ref{fig:5.4}, Table \ref{tab:5.2}). Ghaggar (Punjab/Haryana) records 92.1\% hotspots across 101 samples (mean WQI 129.7, mean BOD 15.22 mg/L), while Damanganga (Gujarat/Daman) exhibits extreme industrial BOD loading averaging 24.39 mg/L yet preserves 6.06 mg/L mean DO. Conversely, Karamana (Kerala) exhibits severe sewage-driven hypoxia where mean DO drops to 3.47 mg/L (66.7\% hotspots, mean WQI 120.0). At the clean extreme, forested Western Ghats basins---Chaliyar (0.59 mg/L BOD, 6.96 mg/L DO), Achenkoil, Khandepar, Talpona, and Kallada---maintain 0.0\% hotspots across every sample.

\begin{figure}[H]
\centering
\includegraphics[width=0.88\textwidth]{figures_23ct4706/fig5_3_basin_ranking_bar.png}
\caption{River-Wise Mean Bounded WQI Comparison Across Basins}\label{fig:5.3}
\end{figure}

\begin{figure}[H]
\centering
\includegraphics[width=0.94\textwidth]{figures_23ct4706/fig5_4_hotspots_vs_clean_bar.png}
\caption{Hotspot Breach Rates vs. Cleanest Basins ($\ge 10$ Samples)}\label{fig:5.4}
\end{figure}

\begin{table}[H]
\centering\small
\caption{Five Most Polluted and Cleanest River Basins ($\ge 10$ Samples)}\label{tab:5.2}
\begin{tabular}{|p{0.07\textwidth}|p{0.21\textwidth}|p{0.11\textwidth}|p{0.11\textwidth}|p{0.22\textwidth}|p{0.10\textwidth}|p{0.10\textwidth}|}
\hline
\cellcolor{tblheader}\textbf{Rank} & \cellcolor{tblheader}\textbf{Stressed River} & \cellcolor{tblheader}\textbf{Hotspot \%} & \cellcolor{tblheader}\textbf{Mean WQI} & \cellcolor{tblheader}\textbf{Clean Basin} & \cellcolor{tblheader}\textbf{Hotspot \%} & \cellcolor{tblheader}\textbf{Mean WQI} \\ \hline
1 & Ghaggar ($n=101$) & 92.1\% & 129.7 & Kallada ($n=10$) & 0.0\% & 52.6 \\ \hline
2 & Kalu ($n=10$) & 80.0\% & 108.0 & Talpona ($n=10$) & 0.0\% & 62.3 \\ \hline
3 & Kolak ($n=14$) & 78.6\% & 110.2 & Achenkoil ($n=26$) & 0.0\% & 64.0 \\ \hline
4 & Umtrew ($n=12$) & 75.0\% & 81.5 & Chaliyar ($n=23$) & 0.0\% & 65.2 \\ \hline
5 & Karamana ($n=12$) & 66.7\% & 120.0 & Khandepar ($n=16$) & 0.0\% & 65.5 \\ \hline
\end{tabular}
\end{table}

\section*{5.3 Geospatial Distribution \& Regional Mapping}\label{sec:5.3}
Tab 1 plots station-level severity across India using Plotly \texttt{scatter\_map} and Folium cluster layers (Figure \ref{fig:5.5}, Figure \ref{fig:5.6}). Dense hotspot clusters appear across north-western Haryana/Punjab (Ghaggar), Gujarat/Daman industrial corridors (Damanganga, Kolak), Maharashtra (Kalu, Kundalika), and localized urban drains in Kerala (Karamana), while most coastal Western Ghats tributaries remain green/safe.

\begin{figure}[H]
\centering
\includegraphics[width=0.92\textwidth]{figures_23ct4706/fig5_5_dashboard_tab2_geospatial.png}
\caption{Geospatial Hotspot Explorer Dashboard Composite View}\label{fig:5.5}
\end{figure}

\begin{figure}[H]
\centering
\includegraphics[width=0.84\textwidth]{figures_23ct4706/fig5_6_india_river_map.png}
\caption{India River Water Quality Geographical Map (439 Station Codes)}\label{fig:5.6}
\end{figure}

\section*{5.4 Pollutant Correlations \& Machine Learning Modeling}\label{sec:5.4}
Figure \ref{fig:5.7} and Figure \ref{fig:5.8} illustrate physicochemical Pearson correlations alongside ML benchmarks across 1,654 complete records (Table \ref{tab:5.3}). Dissolved Oxygen correlates negatively with WQI ($r = -0.583$), reflecting oxygen sag during organic decomposition, whereas Nitrate ($+0.348$), BOD ($+0.344$), and Conductivity ($+0.254$) correlate positively. Notice that raw uncleaned pH outliers dampened linear correlation ($r = +0.087$), underscoring why linear Ridge Regression fails ($R^2 = 0.2715$) while Random Forest attains $R^2 = 0.8542$ (5-fold CV $0.8612 \pm 0.0031$) and tight test alignment (Figure \ref{fig:5.9}). Under Gini MDI importance, BOD drives 70.43\% of tree splits, yet omitting BOD in our five-probe Zero-BOD Random Forest still yields $R^2 = 0.7698$ (MAE 11.31). The Hotspot Classifier achieves 92.75\% accuracy, 96.97\% precision, 74.42\% recall, 0.8421 F1, and 0.9618 ROC-AUC, while compliance scoring (Figure \ref{fig:5.10}) confirms BOD (68.6\%) and Coliform (51.2\%) drive most CPCB violations.

\begin{figure}[H]
\centering
\includegraphics[width=0.92\textwidth]{figures_23ct4706/fig5_7_dashboard_tab5_ml_corr.png}
\caption{Correlation Matrix and AI/ML Predictive Intelligence Tab View}\label{fig:5.7}
\end{figure}

\begin{table}[H]
\centering\small
\caption{Pearson Correlation of Parameters with WQI and ML Benchmarks}\label{tab:5.3}
\begin{tabular}{|p{0.26\textwidth}|p{0.14\textwidth}|p{0.28\textwidth}|p{0.22\textwidth}|}
\hline
\cellcolor{tblheader}\textbf{Parameter ($r$ vs WQI)} & \cellcolor{tblheader}\textbf{Pearson $r$} & \cellcolor{tblheader}\textbf{ML Model ($n=1,654$)} & \cellcolor{tblheader}\textbf{Test $R^2$ / MAE} \\ \hline
Dissolved Oxygen & $-0.583$ & Random Forest Regressor & $0.8542$ / $9.5991$ \\ \hline
Nitrate + Nitrite & $+0.348$ & Gradient Boosting Regressor & $0.8522$ / $9.6125$ \\ \hline
BOD (5-day) & $+0.344$ & Zero-BOD Rapid RF (5 Probes) & $0.7698$ / $11.3078$ \\ \hline
Conductivity (EC) & $+0.254$ & Support Vector Regressor (SVR) & $0.3214$ / $20.3204$ \\ \hline
Temperature / pH & $-0.111$ / $+0.087$ & Ridge Regression (L2 Baseline) & $0.2715$ / $19.1896$ \\ \hline
\end{tabular}
\end{table}

\begin{figure}[H]
\centering
\includegraphics[width=0.72\textwidth]{figures_23ct4706/fig5_8_corr_heatmap.png}
\caption{Physicochemical Parameter and WQI Pearson Correlation Heatmap}\label{fig:5.8}
\end{figure}

\begin{figure}[H]
\centering
\includegraphics[width=0.96\textwidth]{figures_23ct4706/fig5_9_ml_actual_vs_pred.png}
\caption{ML Regression R$^2$ Benchmark, MDI Importance and Actual vs. Predicted Fit}\label{fig:5.9}
\end{figure}

\begin{figure}[H]
\centering
\includegraphics[width=0.84\textwidth]{figures_23ct4706/fig5_10_compliance_scorecard.png}
\caption{CPCB Designated Best Use (Class B) Parameter Compliance Scorecard}\label{fig:5.10}
\end{figure}

\section*{5.5 Temporal Dynamics \& Compliance Validation}\label{sec:5.5}
Figures \ref{fig:5.11} through \ref{fig:5.14} trace longitudinal behavior and ecological quadrants. Annual hotspot prevalence declined from 44.8\% in 2003 ($n=87$, mean WQI 101.2) through 35.3\% in 2005 ($n=119$) to a 12-year minimum of 20.2\% in 2012 ($n=292$, mean WQI 71.1), coinciding with sewage treatment expansions under the NRCP, before rebounding to 28.2\% in 2013 ($n=259$) and 30.6\% in 2014 ($n=245$). Note that 2004 contains only $n=2$ stations (50.0\%) and is flagged explicitly as an insufficient sample year. Across all 1,988 records, 548 Critical Hotspots (27.6%), 1,035 Moderately Stressed (52.1%), and 405 Clean / Good (20.4%) stations populate the log-scale DO vs. BOD suffocation matrix cleanly.

\begin{figure}[H]
\centering
\includegraphics[width=0.92\textwidth]{figures_23ct4706/fig5_11_dashboard_tab3_temporal.png}
\caption{Temporal Dynamics and WQI Diagnostic Dashboard View}\label{fig:5.11}
\end{figure}

\begin{figure}[H]
\centering
\includegraphics[width=0.94\textwidth]{figures_23ct4706/fig5_12_temporal_trend.png}
\caption{Longitudinal 12-Year Trajectory (2003--2014) of Hotspots and WQI}\label{fig:5.12}
\end{figure}

\begin{figure}[H]
\centering
\includegraphics[width=0.76\textwidth]{figures_23ct4706/fig5_13_severity_donut.png}
\caption{Statutory Water Quality Severity Distribution ($n = 1,988$)}\label{fig:5.13}
\end{figure}

\begin{figure}[H]
\centering
\includegraphics[width=0.84\textwidth]{figures_23ct4706/fig5_14_do_bod_quadrant.png}
\caption{Aquatic Life Suffocation Matrix (DO vs. Log-Scale BOD Quadrant)}\label{fig:5.14}
\end{figure}

\clearpage
\section*{5.6 Academic Limitations \& Causality Considerations}\label{sec:5.6}
Six methodological caveats frame interpretation of these results:
\begin{itemize}[leftmargin=0.6cm, itemsep=3pt]
  \item \textbf{Formulaic surrogate circularity:} Because the six full-feature ML predictors are direct inputs to the bounded WAWQI formula, the $R^2 = 0.8542$ fit represents a noise-tolerant surrogate rather than an independent lab bio-assay; genuine lag-reduction novelty lies in the five-probe Zero-BOD model ($R^2 = 0.7698$).
  \item \textbf{Reach-level geocoding:} Coordinates derive from river/town anchors and state centroids with MD5 jitter ($\pm 5$ km to $\pm 25$ km) rather than GPS bankside surveys.
  \item \textbf{Historical cutoff:} Data spans 2003--2014 and excludes post-2015 trends, heavy metals (Pb, As, Cr), and microplastics.
  \item \textbf{Sparse early sample in 2004:} Only two rows exist for 2004, so trend comparisons should evaluate 2003 and 2005--2014.
  \item \textbf{Transcription outliers:} Extreme raw pH (67,115.0) and coliform ($5.11 \times 10^8$) entries reflect multi-agency spreadsheet noise bounded via $q_i \le 250.0$.
  \item \textbf{Classifier precision-recall tradeoff:} Hotspot precision (96.97\%) exceeds recall (74.42\%) by design to minimize costly false-alarm enforcement dispatches.
\end{itemize}

\clearpage
% =========================================================================
% CHAPTER 6: FUTURE ENHANCEMENTS AND CONCLUSION
% =========================================================================
\textbf{\fontsize{14}{17}\selectfont CHAPTER 6}\label{ch:6}
\begin{center}
{\fontsize{15}{18}\selectfont\textbf{FUTURE ENHANCEMENTS AND CONCLUSION}}
\end{center}

\section*{6.1 Future Enhancements}\label{sec:6.1}
\begin{itemize}[leftmargin=0.6cm, itemsep=4pt]
  \item \textbf{Live CPCB telemetry ingestion.} Replace static 2003--2014 CSV snapshots with authenticated scheduled ingestion from CPCB Real-Time Water Quality Monitoring Stations (RTWQMS).
  \item \textbf{Satellite remote sensing fusion.} Pair European Space Agency Sentinel-2 multispectral bands with station telemetry to track surface turbidity and algal blooms across unmonitored river stretches.
  \item \textbf{Edge IoT buoy deployment.} Embed the compact Zero-BOD Random Forest model onto low-power microcontrollers (ESP32/LoRaWAN) for continuous river buoy screening.
  \item \textbf{Verified GPS shapefiles and heavy metals.} Replace deterministic reach anchors with surveyed CPCB station coordinates and incorporate heavy-metal and microplastic assays.
  \item \textbf{Cloud authentication hardening.} Deploy the Docker container behind an HTTPS reverse proxy enforcing OAuth2/JWT access control before public internet exposure.
\end{itemize}

\section*{6.2 Conclusion}\label{sec:6.2}
Aqua-Sight demonstrates an end-to-end visual analytics and predictive intelligence pipeline over 1,991 raw CPCB river records spanning 2003--2014. Resolving 761 missing state strings retained 1,988 validated observations across 439 station codes and 196 parsed river labels, while bounding parameter sub-indices at 250.0 neutralized severe pH and bacterial transcription glitches. Multi-parameter statutory screening isolated 548 Critical Hotspots (27.57\%), distinguishing industrial BOD surges in Damanganga (24.39 mg/L) and municipal hypoxia in Karamana (3.47 mg/L DO) from pristine Western Ghats rivers such as Chaliyar and Achenkoil (0.0\% hotspots).

Non-linear Random Forest modeling achieved $R^2 = 0.8542$ against Ridge Regression at $R^2 = 0.2715$, identifying BOD as driving 70.43\% of index splits. Crucially, the five-probe Zero-BOD model retained $R^2 = 0.7698$ without waiting five days for lab incubation, while the Hotspot Classifier reached 96.97\% precision and 0.9618 ROC-AUC inside a six-tab Streamlit platform validated by four automated E2E integrity tests.

\clearpage
% =========================================================================
% REFERENCES
% =========================================================================
\begin{center}
{\fontsize{14}{17}\selectfont\textbf{REFERENCES}}\label{ch:ref}
\end{center}
\vspace{6pt}
\small
\begin{enumerate}[label={[\arabic*]}, leftmargin=0.85cm, itemsep=5pt]
  \item Central Pollution Control Board (CPCB), ``Polluted River Stretches for Restoration of Water Quality,'' Ministry of Environment, Forest and Climate Change, Government of India, New Delhi, Tech. Rep., 2024.
  \item A. Sharma and S. Roy, ``Rapid in-situ estimation of river water quality index using surrogate physical probe sensors,'' \textit{Science of The Total Environment (STOTEN)}, vol. 892, p. 164710, 2023.
  \item R. M. Brown, N. I. McClelland, R. A. Deininger, and R. G. Tozer, ``A water quality index---Do we dare?,'' \textit{Water \& Sewage Works}, vol. 117, no. 10, pp. 339--343, 1970.
  \item Bureau of Indian Standards (BIS), ``Indian Standard Drinking Water Specifications (Second Revision),'' IS 10500:2012, New Delhi, India, 2012.
  \item M. Patel, K. Gupta, and H. Das, ``Mathematical bounding of weighted arithmetic water quality indices: Mitigating outlier distortion in multi-parameter monitoring,'' \textit{Environmental Monitoring and Assessment}, vol. 195, no. 4, p. 412, 2023.
  \item P. Kumar, V. K. Singh, and R. Sharma, ``Ensemble tree-based machine learning for non-linear surface water quality estimation across dynamic river basins,'' \textit{Water Research}, vol. 248, p. 120892, 2024.
  \item World Health Organization (WHO), \textit{Guidelines for Drinking-Water Quality: Fourth Edition Incorporating the First and Second Addenda}. Geneva: WHO, 2022.
  \item United Nations, ``Transforming our World: The 2030 Agenda for Sustainable Development (Goal 6: Clean Water and Sanitation),'' New York, NY, USA, 2015.
  \item Kaggle / Central Pollution Control Board, ``Indian Water Quality Data (\texttt{water\_dataX.csv}),'' National Water Quality Monitoring Programme Archive (2003--2014).
  \item Government of India, ``The Water (Prevention and Control of Pollution) Act, 1974 (Sections 33A \& 41),'' Central Acts Archive.
  \item W. McKinney, ``Data structures for statistical computing in Python,'' in \textit{Proc. 9th Python in Science Conf. (SciPy)}, 2010, pp. 56--61.
  \item C. R. Harris et al., ``Array programming with NumPy,'' \textit{Nature}, vol. 585, pp. 357--362, 2020.
  \item F. Pedregosa et al., ``Scikit-learn: Machine Learning in Python,'' \textit{Journal of Machine Learning Research}, vol. 12, pp. 2825--2830, 2011.
  \item B. Shneiderman, ``The eyes have it: A task by data type taxonomy for information visualizations,'' in \textit{Proc. IEEE Symp. Visual Languages}, 1996, pp. 336--343.
  \item E. R. Tufte, \textit{The Visual Display of Quantitative Information}, 2nd ed. Cheshire, CT: Graphics Press, 2001.
  \item Streamlit Inc., ``Streamlit Documentation: Caching, Layout, and Download Components,'' 2025. [Online]. Available: \url{https://docs.streamlit.io}
  \item Plotly Technologies Inc., ``Plotly Python Open Source Graphing Library,'' 2025. [Online]. Available: \url{https://plotly.com/python/}
  \item Folium Contributors, ``Folium: Python Data, Leaflet.js Maps,'' 2025. [Online]. Available: \url{https://python-visualization.github.io/folium/}
  \item J. D. Hunter, ``Matplotlib: A 2D graphics environment,'' \textit{Computing in Science \& Engineering}, vol. 9, no. 3, pp. 90--95, 2007.
  \item Docker Inc., ``Dockerfile and Docker Compose Reference,'' 2025. [Online]. Available: \url{https://docs.docker.com/}
\end{enumerate}

\end{document}
"""


def main():
    with open(OUT_TEX, "w", encoding="utf-8") as f:
        f.write(LATEX_SOURCE.lstrip())
    print(f"[SUCCESS] Wrote 23CT4706 LaTeX report: {OUT_TEX} ({len(LATEX_SOURCE.splitlines())} lines)")

    with zipfile.ZipFile(OUT_ZIP, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.write(OUT_TEX, arcname="AquaSight_23CT4706_Report.tex")
        for fn in sorted(os.listdir(FIG_DIR)):
            if fn.lower().endswith(".png"):
                zf.write(os.path.join(FIG_DIR, fn), arcname=f"figures_23ct4706/{fn}")
    print(f"[SUCCESS] Packaged Overleaf ZIP: {OUT_ZIP} ({round(os.path.getsize(OUT_ZIP)/1024, 1)} KB)")


if __name__ == "__main__":
    main()
