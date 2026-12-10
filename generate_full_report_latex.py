"""
Generates the complete LaTeX source (`AquaSight_Full_Project_Report.tex`)
and Overleaf-ready archive (`AquaSight_Full_Report_Overleaf.zip`) mirroring
every chapter, section, table, figure, reference, and appendix of
`AquaSight_Full_Project_Report_Final.docx` with double-line page borders
and DSU Dept of CST template formatting.
"""

import os
import re
import zipfile
import report_sections_p1 as p1
import report_sections_p2 as p2

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FIG_DIR = os.path.join(BASE_DIR, "report_figures")
OUT_TEX = os.path.join(BASE_DIR, "AquaSight_Full_Project_Report.tex")
OUT_ZIP = os.path.join(BASE_DIR, "AquaSight_Full_Report_Overleaf.zip")


def tex_escape(text):
    """Safely escapes prose for pdflatex (UTF-8) while preserving readable math symbols."""
    if text is None:
        return ""
    s = str(text)
    # Normalize special characters first before escaping backslashes
    s = s.replace("\u201c", "``").replace("\u201d", "''")
    s = s.replace("\u2018", "`").replace("\u2019", "'")
    s = s.replace("\u2013", "--").replace("\u2014", "---")
    s = s.replace("\u00a0", " ")

    # Placeholders for symbols that become math tokens after escaping
    TOKENS = {
        "\u00b2": "TEXSUP2",     # ²
        "\u00b0": "TEXDEG",      # °
        "\u00b5": "TEXMU",       # µ
        "\u03bc": "TEXMU",       # μ
        "\u00b1": "TEXPM",       # ±
        "\u2265": "TEXGE",       # ≥
        "\u2264": "TEXLE",       # ≤
        "\u00d7": "TEXTIMES",    # ×
        "->": "TEXARROW",
    }
    for k, tok in TOKENS.items():
        s = s.replace(k, tok)

    # Escape LaTeX specials
    s = s.replace("\\", r"\textbackslash{}")
    s = s.replace("{", r"\{").replace("}", r"\}")
    s = s.replace("&", r"\&")
    s = s.replace("%", r"\%")
    s = s.replace("$", r"\$")
    s = s.replace("#", r"\#")
    s = s.replace("_", r"\_")
    s = s.replace("^", r"\^{}")
    s = s.replace("~", r"\textasciitilde{}")

    # Restore math tokens safely
    s = s.replace("TEXSUP2", r"\textsuperscript{2}")
    s = s.replace("TEXDEG", r"$^\circ$")
    s = s.replace("TEXMU", r"$\mu$")
    s = s.replace("TEXPM", r"$\pm$")
    s = s.replace("TEXGE", r"$\ge$")
    s = s.replace("TEXLE", r"$\le$")
    s = s.replace("TEXTIMES", r"$\times$")
    s = s.replace("TEXARROW", r"$\rightarrow$")
    return s


class LaTeXBuilder:
    def __init__(self):
        self.lines = []
        self.in_itemize = False

    def close_itemize(self):
        if self.in_itemize:
            self.lines.append(r"\end{itemize}")
            self.in_itemize = False

    def emit(self, s):
        self.lines.append(s)

    def add_chapter_heading(self, doc, num, title):
        self.close_itemize()
        self.emit(rf"\chapter*{{CHAPTER {num}\\[6pt]\centering {tex_escape(title.upper())}}}")
        self.emit(r"\thispagestyle{reportstyle}")
        self.emit(rf"\addcontentsline{{toc}}{{chapter}}{{CHAPTER {num}: {tex_escape(title.upper())}}}")
        self.emit(r"\markboth{}{}")

    def add_section_heading(self, doc, title):
        self.close_itemize()
        clean_t = tex_escape(title)
        self.emit(rf"\section*{{{clean_t}}}")
        self.emit(rf"\addcontentsline{{toc}}{{section}}{{{clean_t}}}")

    def add_subsection_heading(self, doc, title):
        self.close_itemize()
        clean_t = tex_escape(title)
        self.emit(rf"\subsection*{{{clean_t}}}")

    def add_para(self, doc, text, space_after=6, align=None, size=11, line_spacing=1.35):
        self.close_itemize()
        self.emit(tex_escape(text))
        self.emit("")

    def add_bullet(self, doc, text, bold_prefix=""):
        if not self.in_itemize:
            self.emit(r"\begin{itemize}[leftmargin=0.6cm, itemsep=3pt]")
            self.in_itemize = True
        prefix = rf"\textbf{{{tex_escape(bold_prefix)}}} " if bold_prefix else ""
        self.emit(rf"  \item {prefix}{tex_escape(text)}")

    def add_code_block(self, doc, code_lines):
        self.close_itemize()
        self.emit(r"\begin{verbatim}")
        for ln in code_lines:
            # Convert Unicode box-drawing chars to clean ASCII for pdflatex verbatim
            safe_ln = (ln.replace("├──", "|--")
                         .replace("└──", "`--")
                         .replace("│", "|"))
            self.emit(safe_ln)
        self.emit(r"\end{verbatim}")

    def add_styled_table(self, doc, caption, headers, rows, col_widths, font_size=9.5, header_center=True):
        self.close_itemize()
        total_w = sum(col_widths)
        # Convert col_widths proportionally to \textwidth fractions
        specs = []
        for w in col_widths:
            frac = max(0.08, (w / total_w) * 0.94)
            specs.append(rf"p{{{frac:.3f}\textwidth}}")
        col_spec = "|" + "|".join(specs) + "|"

        self.emit(r"\begin{table}[H]")
        self.emit(r"\centering")
        self.emit(r"\small")
        if caption:
            m = re.match(r"^Table\s+([A-Z0-9]+\.\d+)\.\s*(.*)$", caption)
            if m:
                tnum, tdesc = m.group(1), m.group(2)
                self.emit(rf"\renewcommand{{\thetable}}{{{tnum}}}")
                self.emit(rf"\caption{{{tex_escape(tdesc)}}}")
            else:
                self.emit(rf"\caption*{{{tex_escape(caption)}}}")
        self.emit(rf"\begin{{tabular}}{{{col_spec}}}")
        self.emit(r"\hline")
        hdr_cells = [rf"\cellcolor{{tblheader}}\textbf{{{tex_escape(h)}}}" for h in headers]
        self.emit(" & ".join(hdr_cells) + r" \\ \hline")
        for r in rows:
            cells = []
            for c_idx, val in enumerate(r):
                txt = tex_escape(str(val))
                if c_idx == 0 and len(headers) >= 3 and "ID" not in headers[0] and "Sl." not in headers[0]:
                    txt = rf"\textbf{{{txt}}}"
                cells.append(txt)
            self.emit(" & ".join(cells) + r" \\ \hline")
        self.emit(r"\end{tabular}")
        self.emit(r"\end{table}")
        self.emit("")

    def add_figure(self, doc, img_path, fig_caption, width_inches=6.1, description_para=""):
        self.close_itemize()
        rel_img = "report_figures/" + os.path.basename(img_path)
        frac = min(0.98, width_inches / 6.37)
        self.emit(r"\begin{figure}[H]")
        self.emit(r"\centering")
        self.emit(rf"\includegraphics[width={frac:.2f}\textwidth]{{{rel_img}}}")
        m = re.match(r"^Figure\s+(\d+\.\d+)\.\s*(.*)$", fig_caption)
        if m:
            fnum, fdesc = m.group(1), m.group(2)
            self.emit(rf"\renewcommand{{\thefigure}}{{{fnum}}}")
            self.emit(rf"\caption{{\textit{{{tex_escape(fdesc)}}}}}")
        else:
            self.emit(rf"\caption*{{\textit{{{tex_escape(fig_caption)}}}}}")
        self.emit(r"\end{figure}")
        if description_para:
            self.emit(tex_escape(description_para))
            self.emit("")


class DummyParagraphFormat:
    def __setattr__(self, name, value):
        pass


class DummyParagraph:
    def __init__(self, builder):
        self.builder = builder
        self.paragraph_format = DummyParagraphFormat()
        self.alignment = None
        self.runs = []


class DummyDoc:
    def __init__(self, builder):
        self.builder = builder

    def add_section(self, *args, **kwargs):
        class DummySec:
            _sectPr = type("PR", (), {"find": lambda *a: None, "append": lambda *a: None})()
        return DummySec()

    def add_paragraph(self, text=""):
        return DummyParagraph(self.builder)

    def add_page_break(self):
        self.builder.close_itemize()
        self.builder.emit(r"\clearpage")


def build_latex_preamble():
    return r"""\documentclass[12pt,a4paper,oneside]{report}

\usepackage[utf8]{inputenc}
\usepackage[T1]{fontenc}
\usepackage{amsmath}
\usepackage{mathptmx} % Times New Roman font
\usepackage[a4paper, top=0.9in, bottom=0.9in, left=0.95in, right=0.95in, headheight=24pt]{geometry}
\usepackage{graphicx}
\usepackage{float}
\usepackage[table]{xcolor}
\usepackage{array}
\usepackage{enumitem}
\usepackage{fancyhdr}
\usepackage{titlesec}
\usepackage{tocloft}
\usepackage{caption}
\usepackage{tikz}
\usepackage{eso-pic}
\usepackage{hyperref}

\definecolor{tblheader}{HTML}{E2E8F0}

\hypersetup{
    colorlinks=true,
    linkcolor=black,
    urlcolor=blue,
    pdftitle={Aqua-Sight: River Water Quality and Pollution Hotspot Analytics Platform},
    pdfauthor={Chaitanya}
}

% Double-line page border around every page matching the university template
\AddToShipoutPictureBG{%
  \begin{tikzpicture}[remember picture, overlay]
    \draw[line width=1.4pt, black]
      ([xshift=0.42in, yshift=-0.42in]current page.north west)
      rectangle
      ([xshift=-0.42in, yshift=0.42in]current page.south east);
    \draw[line width=0.6pt, black]
      ([xshift=0.47in, yshift=-0.47in]current page.north west)
      rectangle
      ([xshift=-0.47in, yshift=0.47in]current page.south east);
  \end{tikzpicture}%
}

% Running headers and footers for Chapters 1-7, References, and Appendices
\fancypagestyle{reportstyle}{
  \fancyhf{}
  \fancyhead[C]{\fontsize{9}{11}\selectfont \textbf{AQUA-SIGHT: RIVER WATER QUALITY AND POLLUTION HOTSPOT ANALYTICS PLATFORM}}
  \fancyfoot[L]{\fontsize{10}{12}\selectfont \textbf{Dept of CST}}
  \fancyfoot[R]{\fontsize{10}{12}\selectfont \textbf{\thepage}}
  \renewcommand{\headrulewidth}{0.6pt}
  \renewcommand{\footrulewidth}{0.6pt}
}

% Clean section typography
\titleformat{\section}{\normalfont\fontsize{12.5}{15}\selectfont\bfseries}{}{0pt}{}
\titlespacing*{\section}{0pt}{12pt}{6pt}
\titlespacing*{\chapter}{0pt}{4pt}{12pt}

\setlength{\parindent}{0pt}
\setlength{\parskip}{6pt}
\renewcommand{\baselinestretch}{1.25}

\captionsetup[table]{labelfont=bf, textfont=bf, justification=centering, skip=4pt}
\captionsetup[figure]{labelfont=it, textfont=it, justification=centering, skip=4pt}

\begin{document}
"""


def build_latex_front_matter():
    univ_hdr = r"""
\begin{center}
{\fontsize{21}{25}\selectfont\textbf{Dayananda Sagar University}}\\[4pt]
{\fontsize{15}{18}\selectfont\textbf{School of Engineering}}\\[3pt]
{\fontsize{9.5}{12}\selectfont\textbf{Devarakaggalahalli, Harohalli, Kanakapura Road, Bengaluru, Karnataka -- 562112}}\\[16pt]
{\fontsize{14.5}{18}\selectfont\textbf{Department of Computer Science \& Technology}}\\[14pt]
\end{center}
"""
    fm = [r"\pagestyle{empty}", r"\pagenumbering{roman}"]

    # PAGE 1: TITLE PAGE
    fm.append(univ_hdr + r"""
\begin{center}
{\fontsize{12}{15}\selectfont\textbf{Interactive Data Visualization \& Analytics}}\\[14pt]
{\fontsize{11}{14}\selectfont\textbf{Project Report on}}\\[12pt]
{\fontsize{15}{20}\selectfont\textbf{AQUA-SIGHT: RIVER WATER QUALITY AND\\POLLUTION HOTSPOT ANALYTICS PLATFORM}}\\[26pt]
{\fontsize{10.5}{13}\selectfont\textbf{Submitted By}}\\[10pt]
{\fontsize{11.5}{16}\selectfont\textbf{CHAITANYA [STUDENT USN]\\{[TEAM MEMBER NAME]} [USN]}}\\[36pt]
{\fontsize{11}{14}\selectfont\textbf{Under the supervision of}}\\[12pt]
{\fontsize{11.5}{16}\selectfont\textbf{[Guide Name]\\Associate Professor,\\Department of Computer Science and Technology\\AY 2026-2027}}
\end{center}
\clearpage
""")

    # PAGE 2: CERTIFICATE
    fm.append(univ_hdr + r"""
\begin{center}
{\fontsize{14.5}{18}\selectfont\textbf{CERTIFICATE}}
\end{center}
\vspace{8pt}
This is to certify that the project entitled ``Aqua-Sight: River Water Quality and Pollution Hotspot Analytics Platform'' is a bonafide work carried out by \textbf{Chaitanya ([STUDENT USN])} in partial fulfilment of the academic requirements for the award of the degree of Bachelor of Technology in Computer Science and Technology, during the academic year \textbf{2026-2027}.

\vspace{8pt}
The work documented in this report describes the Aqua-Sight spatio-temporal data processing pipeline, bounded Water Quality Index formulation, machine learning prediction suite, and containerized Streamlit decision-support platform verified against Central Pollution Control Board historical records. The final assessment and acceptance of the project are subject to the university evaluation process.

\vspace{60pt}
\noindent
\begin{minipage}[t]{0.48\textwidth}
\textbf{[Guide Name]}\\
Associate Professor\\
Department of CST\\
Dayananda Sagar University
\end{minipage}
\hfill
\begin{minipage}[t]{0.48\textwidth}
\raggedleft
\textbf{Dr. M Shahina Parveen}\\
Professor \& Chairperson\\
Department of CST\\
Dayananda Sagar University
\end{minipage}
\clearpage
""")

    # PAGE 3: DECLARATION
    fm.append(univ_hdr + r"""
\begin{center}
{\fontsize{14.5}{18}\selectfont\textbf{DECLARATION}}
\end{center}
\vspace{6pt}
We, \textbf{Chaitanya ([STUDENT USN])}, are students of B.Tech in Computer Science and Technology at the School of Engineering, Dayananda Sagar University. We hereby declare that the project titled ``AQUA-SIGHT: River Water Quality and Pollution Hotspot Analytics Platform'' has been carried out by us and submitted in partial fulfilment of the requirements for the award of the degree of Bachelor of Technology in Computer Science and Technology during the academic year \textbf{2026--2027}.

\vspace{14pt}
\textbf{Student Details:}

\begin{table}[H]
\centering
\begin{tabular}{|p{0.10\textwidth}|p{0.25\textwidth}|p{0.32\textwidth}|p{0.22\textwidth}|}
\hline
\cellcolor{tblheader}\textbf{Sl. No.} & \cellcolor{tblheader}\textbf{USN} & \cellcolor{tblheader}\textbf{Name} & \cellcolor{tblheader}\textbf{Signature} \\ \hline
1 & [STUDENT USN] & Chaitanya & \\ \hline
2 & [TEAMMATE USN] & [Team Member Name] & \\ \hline
\end{tabular}
\end{table}

\vspace{40pt}
Place: Bengaluru\\[10pt]
Date:
\clearpage
""")

    # PAGE 4: ACKNOWLEDGEMENT
    fm.append(r"""
\begin{center}
{\fontsize{14.5}{18}\selectfont\textbf{ACKNOWLEDGEMENT}}
\end{center}
\vspace{12pt}
It is a great pleasure for us to acknowledge the assistance and support of many individuals who have been responsible for the successful completion of this project work.

First, we take this opportunity to express our sincere gratitude to the School of Engineering, Dayananda Sagar University, for providing us with an enriching academic environment to pursue our Bachelor's degree.

We would like to thank Dr. Udaya Kumar Reddy K. R., Dean, School of Engineering, Dayananda Sagar University, for his constant encouragement and expert advice. We also express our sincere thanks to Dr. M Shahina Parveen, Chairperson, Department of Computer Science and Technology, Dayananda Sagar University, for providing the right academic guidance that made our work possible.

We are deeply grateful to our project supervisor for sparing valuable time to guide us at every step of our engineering design, data processing verification, predictive modeling, and evaluation, which paved the way for smooth progress and fruitful completion of the project.

Finally, we thank our family and friends who supported us throughout the semester, and we acknowledge the public water quality monitoring archives published by the Central Pollution Control Board (CPCB) that formed the empirical foundation of this work.
\clearpage
""")

    # PAGE 5: ABSTRACT
    fm.append(r"""
\begin{center}
{\fontsize{14.5}{18}\selectfont\textbf{ABSTRACT}}
\end{center}
\vspace{6pt}
\small
Aqua-Sight is a national river water quality analytics and pollution hotspot intelligence platform built to transform raw, fragmented environmental spreadsheets into an interactive decision-support workspace. Surface water governance in India often stalls on two practical hurdles: archival monitoring tables lack clean geographic coordinates or standardized state labels, and statutory Biochemical Oxygen Demand (BOD5) laboratory assays require a five-day incubation window that delays emergency field intervention. Aqua-Sight ingests 1,991 historical monitoring records from the Central Pollution Control Board (CPCB) spanning 2003 through 2014, validates numeric water chemistry fields, and prepares a repeatable analytical pipeline.

The local engineering pipeline executes automated state recovery, river basin extraction, deterministic geocoding, and composite Water Quality Index (WQI) scoring via Python. Out of 1,991 raw station-year rows, 761 missing state strings are resolved by cross-referencing station codes and location keywords, leaving only 20 records in a fallback inter-state category and 1,988 verified observations across 439 unique station codes. Regular-expression matching parses 196 distinct river labels across major Indian catchments, while MD5 hash-jittered spatial anchoring places every station within Indian territorial bounds without visual overlap.

To stop single extreme bacterial or transcription spikes---such as raw total coliform readings exceeding 511 million MPN/100ml or anomalous raw pH entries of 67,115---from blowing up composite scores, the index engine caps every parameter sub-index at 250.0 under a Weighted Arithmetic Water Quality Index (WAWQI) formulation. Statutory hotspot screening isolates 548 critical pollution events (27.57\% of records) breaching BOD ($>5.0$ mg/L), Dissolved Oxygen ($<4.0$ mg/L), total coliform ($>5,000$ MPN/100ml), or WQI ($>100.0$) limits, contrasting chronically polluted rivers such as Ghaggar (92.1\% hotspots) and Damanganga (mean BOD 24.39 mg/L) against clean Western Ghats catchments like Chaliyar and Khandepar (0.0\% hotspots).

On the predictive intelligence side, benchmarking four supervised regression models over 1,654 complete chemical profiles establishes that non-linear tree ensembles significantly outperform linear baselines: Random Forest achieves test $R^2 = 0.8542$ ($\text{MAE} = 9.5991$, 5-fold CV $R^2 = 0.8612 \pm 0.0031$) compared to Ridge Regression at $R^2 = 0.2715$. Feature importance analysis shows BOD drives 70.43\% of index splits. Most practically, a reduced-feature Zero-BOD Random Forest trained solely on five instant field-probe measurements (temperature, DO, pH, conductivity, nitrate) retains $R^2 = 0.7698$, while a companion classifier predicts hotspot violations at 92.75\% accuracy, 96.97\% precision, and 0.9618 ROC-AUC.

The complete system is exposed through a six-tab Streamlit dashboard packaged with Docker, Docker Compose, an automated Section 33A statutory compliance notice generator, and a four-stage end-to-end verification suite (\texttt{test\_system\_e2e.py}). Following the supplied seven-chapter engineering index, this report documents requirements, system design, mathematical formulations, module implementation, empirical charts, deployment configuration, limitations, references, and appendices while carefully separating measured observations from deployment assumptions.

\vspace{6pt}
Keywords: Aqua-Sight, Water Quality Index (WAWQI), pollution hotspot detection, Random Forest, Zero-BOD rapid sensing, CPCB, Streamlit, Plotly, Folium, Docker, environmental analytics.
\normalsize
\clearpage
""")

    # PAGES 6-9: AUTO-GENERATED TOC, LOF, LOT
    fm.append(r"""
\renewcommand{\contentsname}{\centering\fontsize{14}{17}\selectfont\textbf{TABLE OF CONTENTS}}
\tableofcontents
\clearpage

\renewcommand{\listfigurename}{\centering\fontsize{14}{17}\selectfont\textbf{LIST OF FIGURES}}
\listoffigures
\clearpage

\renewcommand{\listtablename}{\centering\fontsize{14}{17}\selectfont\textbf{LIST OF TABLES}}
\listoftables
\clearpage
""")

    # PAGE 10: LIST OF ABBREVIATIONS
    fm.append(r"""
\begin{center}
{\fontsize{14}{17}\selectfont\textbf{LIST OF ABBREVIATIONS}}
\end{center}
\begin{table}[H]
\centering\small
\renewcommand{\thetable}{A.1}
\caption{Abbreviations and meanings}
\begin{tabular}{|p{0.22\textwidth}|p{0.70\textwidth}|}
\hline
\cellcolor{tblheader}\textbf{Abbreviation} & \cellcolor{tblheader}\textbf{Meaning} \\ \hline
AI & Artificial Intelligence \\ \hline
AUC & Area Under the Receiver Operating Characteristic Curve \\ \hline
BIS & Bureau of Indian Standards \\ \hline
BOD & Biochemical Oxygen Demand (5-day assay, mg/L) \\ \hline
CETP & Common Effluent Treatment Plant \\ \hline
CPCB & Central Pollution Control Board \\ \hline
CSV & Comma-Separated Values \\ \hline
CV & Cross-Validation (5-Fold) \\ \hline
DO & Dissolved Oxygen (mg/L) \\ \hline
EC & Electrical Conductivity ($\mu$mhos/cm) \\ \hline
ETL & Extract, Transform, Load \\ \hline
GB & Gradient Boosting Regressor \\ \hline
GIS & Geographic Information System \\ \hline
JSON & JavaScript Object Notation \\ \hline
MAE & Mean Absolute Error \\ \hline
MD5 & Message-Digest Algorithm 5 (used for deterministic map jitter) \\ \hline
MDI & Mean Decrease in Impurity (Random Forest feature importance) \\ \hline
ML & Machine Learning \\ \hline
MPN & Most Probable Number (bacterial coliform count per 100 ml) \\ \hline
NRCP & National River Conservation Plan \\ \hline
NWMP & National Water Quality Monitoring Programme \\ \hline
RF & Random Forest \\ \hline
RMSE & Root Mean Squared Error \\ \hline
SDG & United Nations Sustainable Development Goal \\ \hline
STP & Sewage Treatment Plant \\ \hline
SVR & Support Vector Regressor \\ \hline
UI & User Interface \\ \hline
WAWQI & Weighted Arithmetic Water Quality Index \\ \hline
WHS & Water Health Score (0--100 inverted purity scale) \\ \hline
\end{tabular}
\end{table}
\clearpage
""")

    # Activate Chapter style and restart Arabic page numbering at 1
    fm.append(r"""
\pagenumbering{arabic}
\setcounter{page}{1}
\pagestyle{reportstyle}
""")
    return "\n".join(fm)


def monkey_patch_to_latex(builder):
    """Redirects helper calls in report_sections_p1 and p2 to LaTeXBuilder."""
    for mod in (p1, p2):
        mod.add_chapter_heading = builder.add_chapter_heading
        mod.add_section_heading = builder.add_section_heading
        mod.add_subsection_heading = builder.add_subsection_heading
        mod.add_para = builder.add_para
        mod.add_bullet = builder.add_bullet
        mod.add_code_block = builder.add_code_block
        mod.add_styled_table = builder.add_styled_table
        mod.add_figure = builder.add_figure
        mod.configure_page_margins = lambda *a: None
        mod.setup_chapter_header_footer = lambda *a: None
        mod.clear_header_footer = lambda *a: None

    # Special hook in p2 for REFERENCES / APPENDICES headings created via add_run
    orig_add_run = p2.add_run
    def latex_add_run(p, text, **kwargs):
        if text == "REFERENCES":
            builder.close_itemize()
            builder.emit(r"\chapter*{REFERENCES}")
            builder.emit(r"\thispagestyle{reportstyle}")
            builder.emit(r"\addcontentsline{toc}{chapter}{REFERENCES}")
        elif text == "APPENDICES":
            builder.close_itemize()
            builder.emit(r"\chapter*{APPENDICES}")
            builder.emit(r"\thispagestyle{reportstyle}")
            builder.emit(r"\addcontentsline{toc}{chapter}{APPENDICES}")
        elif text.startswith("[") and "] " in text:
            builder.emit(tex_escape(text) + "\n")
        return None
    p2.add_run = latex_add_run


def main():
    builder = LaTeXBuilder()
    dummy_doc = DummyDoc(builder)
    monkey_patch_to_latex(builder)

    p1.build_chapters_1_to_4(dummy_doc, FIG_DIR)
    p2.build_chapters_5_to_appendices(dummy_doc, FIG_DIR)
    builder.close_itemize()

    full_tex = "\n".join([
        build_latex_preamble(),
        build_latex_front_matter(),
        "\n".join(builder.lines),
        r"\end{document}"
    ])

    with open(OUT_TEX, "w", encoding="utf-8") as f:
        f.write(full_tex)
    print(f"[SUCCESS] Generated complete LaTeX source: {OUT_TEX} ({len(full_tex.splitlines())} lines)")

    # Package Overleaf-ready ZIP containing .tex + all 21 figures
    with zipfile.ZipFile(OUT_ZIP, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.write(OUT_TEX, arcname="AquaSight_Full_Project_Report.tex")
        for fname in sorted(os.listdir(FIG_DIR)):
            if fname.lower().endswith(".png"):
                zf.write(os.path.join(FIG_DIR, fname), arcname=f"report_figures/{fname}")
    print(f"[SUCCESS] Packaged Overleaf ZIP bundle: {OUT_ZIP}")


if __name__ == "__main__":
    main()
