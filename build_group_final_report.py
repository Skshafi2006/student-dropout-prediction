# -*- coding: utf-8 -*-
"""
Exact Ditto-Copy Group Final Project Report Generator (PDF + DOCX).
Replicates line-for-line visual typography, front matter (i-xi), running headers,
TOC/LOT/LOF/Symbols/Appendices/Abstract layout, light-gray table headers, centered captions,
right-aligned formulas, 5 chapters + References, ZERO borders, ZERO code blocks, and pure Times New Roman.
"""
import os
import shutil
from PIL import Image as PILImage

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT, TA_JUSTIFY
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import (
    BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle,
    Image, PageBreak, Flowable, NextPageTemplate
)

from docx import Document
from docx.shared import Inches, Pt, Mm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls

from group_final_content import get_chapters
from group_final_enrich import enrich_group_final

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LOGO_PATH = os.path.join(BASE_DIR, "static", "images", "sanskriti_logo.png")
BANNER_PATH = os.path.join(BASE_DIR, "static", "images", "diagrams", "sanskriti_banner.png")

PDF_OUT = os.path.join(BASE_DIR, "Group_Final_Dropout_Prediction_Report.pdf")
DOCX_OUT = os.path.join(BASE_DIR, "Group_Final_Dropout_Prediction_Report.docx")

DOWNLOADS_DIR = os.path.join(os.path.expanduser("~"), "Downloads")
ARTIFACTS_DIR = r"C:\Users\ASUS\.gemini\antigravity\brain\048cd362-d952-45b2-8945-35eaf3b18921"

TITLE_UPPER = "AI-BASED PREDICTION OF REASONS FOR STUDENT DROPOUT"
TITLE_MIXED = "AI-Based Prediction of Reasons for Student Dropout"
SUPERVISOR = "Mr. Satyam Dwivedi"

TEAM = [
    ("2302320099", "DESIREDDY RAMESH"),
    ("2302320151", "SHAIK SHAFI"),
    ("2302320119", "SHAIK MOHAMMAD ALI"),
    ("2302320118", "SHAIK MOHAMAD YASEEN"),
]


def to_roman(n):
    vals = [(1000, "m"), (900, "cm"), (500, "d"), (400, "cd"),
            (100, "c"), (90, "xc"), (50, "l"), (40, "xl"),
            (10, "x"), (9, "ix"), (5, "v"), (4, "iv"), (1, "i")]
    res = []
    for v, sym in vals:
        while n >= v:
            res.append(sym)
            n -= v
    return "".join(res)


class Marker(Flowable):
    """Zero-height pass-1 page collector."""
    def __init__(self, kind, key, num="", title="", collector=None):
        super().__init__()
        self.kind = kind
        self.key = key
        self.num = num
        self.title = title
        self.collector = collector
        self.width = 0
        self.height = 0

    def draw(self):
        pass


class GroupFinalDocTemplate(BaseDocTemplate):
    def __init__(self, filename, collector, **kwargs):
        super().__init__(filename, **kwargs)
        self.collector = collector
        self.body_start_abs_page = None

    def handle_flowable(self, flowables):
        f = flowables[0] if flowables else None
        if isinstance(f, Marker):
            abs_p = self.page
            if f.kind == "BODY_START" and self.body_start_abs_page is None:
                self.body_start_abs_page = abs_p
            lbl = self._fmt(abs_p, force_roman=(f.kind in ("FRONT_START", "FRONT_END")))
            if f.kind in ("FRONT_START", "CH_START", "SEC_START"):
                self.collector["starts"][f.key] = lbl
            elif f.kind in ("FRONT_END", "CH_END", "SEC_END"):
                self.collector["ends"][f.key] = lbl
            elif f.kind == "FIG":
                self.collector["figs"].append((f.num, f.title, lbl))
            elif f.kind == "TBL":
                self.collector["tbls"].append((f.num, f.title, lbl))
        super().handle_flowable(flowables)

    def _fmt(self, abs_p, force_roman=False):
        if force_roman or self.body_start_abs_page is None or abs_p < self.body_start_abs_page:
            return to_roman(abs_p)
        return str(abs_p - self.body_start_abs_page + 1)


def make_onpage(mode, doc_ref):
    def _on_page(canvas, doc):
        W, H = A4
        canvas.saveState()
        abs_p = doc.page
        if mode == "cover":
            # Page 1 Cover matches PDF #2 cleanly: zero header, zero footer
            pass
        elif mode == "front_nohdr":
            # ii, iii, iv: bottom-centered roman only
            canvas.setFont("Times-Roman", 11)
            canvas.drawCentredString(W / 2.0, 36, to_roman(abs_p))
        elif mode == "front_hdr":
            # v..xi (TOC through Abstract): top-left Sanskriti University, Mathura + bottom-centered roman
            canvas.setFont("Times-Roman", 10.5)
            canvas.drawString(72, H - 42, "Sanskriti University, Mathura")
            canvas.setFont("Times-Roman", 11)
            canvas.drawCentredString(W / 2.0, 36, to_roman(abs_p))
        elif mode == "body":
            if doc_ref.body_start_abs_page is None:
                doc_ref.body_start_abs_page = abs_p
            arabic_no = abs_p - doc_ref.body_start_abs_page + 1
            canvas.setFont("Times-Roman", 10.5)
            canvas.drawString(72, H - 42, "Sanskriti University, Mathura")
            canvas.setFont("Times-Roman", 11)
            canvas.drawCentredString(W / 2.0, 36, str(arabic_no))
        canvas.restoreState()
    return _on_page


def scaled_image(path, target_width_in=5.8, max_height_in=7.2):
    full = path if os.path.isabs(path) else os.path.join(BASE_DIR, path)
    if not os.path.exists(full):
        return Spacer(1, 10)
    with PILImage.open(full) as im:
        pw, ph = im.size
    w_pt = target_width_in * inch
    h_pt = w_pt * (ph / float(pw))
    max_h = max_height_in * inch
    if h_pt > max_h:
        h_pt = max_h
        w_pt = h_pt * (pw / float(ph))
    img = Image(full, width=w_pt, height=h_pt)
    img.hAlign = "CENTER"
    return img


def get_styles():
    return {
        "cov_title": ParagraphStyle("cov_title", fontName="Times-Bold", fontSize=20, leading=26, alignment=TA_CENTER, spaceAfter=18),
        "cov_rep": ParagraphStyle("cov_rep", fontName="Times-Bold", fontSize=14, leading=18, alignment=TA_CENTER, spaceAfter=14),
        "cov_deg": ParagraphStyle("cov_deg", fontName="Times-Bold", fontSize=12, leading=17, alignment=TA_CENTER, spaceAfter=16),
        "cov_lbl": ParagraphStyle("cov_lbl", fontName="Times-Bold", fontSize=12, leading=17, alignment=TA_CENTER, spaceAfter=8),
        "cov_stu": ParagraphStyle("cov_stu", fontName="Times-Bold", fontSize=11.5, leading=17, alignment=TA_LEFT, leftIndent=82),
        "cov_uni": ParagraphStyle("cov_uni", fontName="Times-Bold", fontSize=12, leading=18, alignment=TA_CENTER, spaceAfter=4),
        "dept": ParagraphStyle("dept", fontName="Times-Bold", fontSize=12.5, leading=17, alignment=TA_CENTER, spaceBefore=12, spaceAfter=10),
        "fh1": ParagraphStyle("fh1", fontName="Times-Bold", fontSize=14, leading=19, alignment=TA_CENTER, spaceBefore=6, spaceAfter=14),
        "ch": ParagraphStyle("ch", fontName="Times-Bold", fontSize=15, leading=21, alignment=TA_CENTER, spaceBefore=4, spaceAfter=14),
        "h2": ParagraphStyle("h2", fontName="Times-Bold", fontSize=13, leading=18, alignment=TA_LEFT, spaceBefore=14, spaceAfter=6),
        "h3": ParagraphStyle("h3", fontName="Times-Bold", fontSize=12, leading=17, alignment=TA_LEFT, spaceBefore=11, spaceAfter=5),
        "h4": ParagraphStyle("h4", fontName="Times-Bold", fontSize=12, leading=17, alignment=TA_LEFT, spaceBefore=9, spaceAfter=4),
        "body": ParagraphStyle("body", fontName="Times-Roman", fontSize=12, leading=26, alignment=TA_JUSTIFY, spaceAfter=14),
        "bullet": ParagraphStyle("bullet", fontName="Times-Roman", fontSize=12, leading=24, alignment=TA_JUSTIFY, leftIndent=22, firstLineIndent=-12, spaceAfter=10),
        "eq": ParagraphStyle("eq", fontName="Times-Italic", fontSize=11.5, leading=17, alignment=TA_CENTER),
        "eq_no": ParagraphStyle("eq_no", fontName="Times-Roman", fontSize=11.5, leading=17, alignment=TA_RIGHT),
        "cap_fig": ParagraphStyle("cap_fig", fontName="Times-Roman", fontSize=11, leading=15, alignment=TA_CENTER, spaceBefore=6, spaceAfter=12),
        "cap_tbl": ParagraphStyle("cap_tbl", fontName="Times-Roman", fontSize=11, leading=15, alignment=TA_CENTER, spaceBefore=8, spaceAfter=6),
        "th": ParagraphStyle("th", fontName="Times-Bold", fontSize=10.5, leading=14, alignment=TA_LEFT),
        "th_c": ParagraphStyle("th_c", fontName="Times-Bold", fontSize=10.5, leading=14, alignment=TA_CENTER),
        "td": ParagraphStyle("td", fontName="Times-Roman", fontSize=10.5, leading=14, alignment=TA_LEFT),
        "td_b": ParagraphStyle("td_b", fontName="Times-Bold", fontSize=10.5, leading=14, alignment=TA_LEFT),
        "td_c": ParagraphStyle("td_c", fontName="Times-Roman", fontSize=10.5, leading=14, alignment=TA_CENTER),
        "toc_b": ParagraphStyle("toc_b", fontName="Times-Bold", fontSize=10, leading=12.5, alignment=TA_LEFT),
        "toc_s": ParagraphStyle("toc_s", fontName="Times-Roman", fontSize=9.8, leading=12, alignment=TA_LEFT),
        "toc_pg": ParagraphStyle("toc_pg", fontName="Times-Roman", fontSize=9.8, leading=12, alignment=TA_LEFT),
        "sig_r": ParagraphStyle("sig_r", fontName="Times-Roman", fontSize=12, leading=18, alignment=TA_RIGHT),
        "sig_l": ParagraphStyle("sig_l", fontName="Times-Bold", fontSize=11.5, leading=18, alignment=TA_LEFT),
        "ref": ParagraphStyle("ref", fontName="Times-Roman", fontSize=11.5, leading=23, alignment=TA_JUSTIFY, spaceAfter=15),
    }


def make_table(rows, col_widths, vpad=4, gray_header=True):
    t = Table(rows, colWidths=col_widths, repeatRows=1)
    style = [
        ("GRID", (0, 0), (-1, -1), 0.6, colors.black),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), vpad),
        ("BOTTOMPADDING", (0, 0), (-1, -1), vpad),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
    ]
    if gray_header:
        style.append(("BACKGROUND", (0, 0), (-1, 0), colors.Color(0.92, 0.92, 0.92)))
    t.setStyle(TableStyle(style))
    return t


def get_symbols():
    return [
        ("AI", "Artificial Intelligence — Algorithmic pattern recognition for academic attrition forecasting."),
        ("ML", "Machine Learning — Supervised tabular ensemble & linear probability classification."),
        ("XAI", "Explainable Artificial Intelligence — Normalized Gini-deficit root-cause reason breakdown."),
        ("RF", "Random Forest — 120-tree bagged decision ensemble calibrated for student risk scoring."),
        ("LR", "Logistic Regression — Scaled linear classification baseline for ROC-AUC benchmarking."),
        ("AUC-ROC", "Area Under the Receiver Operating Characteristic Curve (threshold-free discrimination)."),
        ("G(t)", "Gini Impurity at decision tree node t across class proportions p_k."),
        ("z_j", "StandardScaler normalized value of continuous predictor x_j."),
        ("w_j", "Learned Random Forest global Gini feature importance weight for predictor j."),
        ("d_j", "Weighted deficit severity of feature j below institutional policy limit T_j."),
        ("TP, TN", "True Positives and True Negatives on held-out student risk validation splits."),
        ("FP, FN", "False Positives and False Negatives across predicted risk classifications."),
        ("RBAC", "Role-Based Access Control — 4-tier isolation (Admin, HOD, Mentor, Student)."),
        ("ORM", "Object-Relational Mapping powered by SQLAlchemy over SQLite 3."),
        ("PBKDF2", "Password-Based Key Derivation Function 2 (SHA-256) portable across Windows/macOS."),
        ("CSV", "Comma-Separated Values formatted per RFC 4180 with automatic header alias mapping."),
        ("SOEIT", "School of Engineering & Information Technology, Sanskriti University, Mathura."),
        ("NEP 2020", "National Education Policy 2020 promoting early higher-education learner retention."),
        ("DPDPA", "Digital Personal Data Protection Act, 2023 governing student data privacy."),
        ("NAAC", "National Assessment and Accreditation Council quality assurance guidelines."),
    ]


def get_standards():
    return [
        ("ISO/IEC 25010", "ISO / IEC", "Defines software quality characteristics spanning usability, functional suitability, reliability, and security."),
        ("WCAG 2.1 AA", "W3C WAI", "Web Content Accessibility Guidelines ensuring high-contrast typography and readable risk indicators."),
        ("RFC 8018 (PKCS #5)", "IETF", "Specifies PBKDF2-SHA256 salted password derivation avoiding Apple LibreSSL scrypt crashes."),
        ("RFC 9110", "IETF", "Defines HTTP request/response semantics, status codes (200, 302, 403), and session safety."),
        ("RFC 4180", "IETF", "Governs tabular CSV interchange syntax extended safely by dictionary header aliasing."),
        ("PEP 3333", "PSF", "Defines the WSGI server gateway interface linking Flask application factories cleanly."),
        ("IEEE 830", "IEEE", "Guides structured, testable Software Requirements Specification across project phases."),
        ("ISO/IEC 23053", "ISO / IEC", "Establishes framework trust and human oversight standards for machine learning systems."),
    ]


def get_appendices_index():
    return [
        ("A", "Repository Organization & Cross-Platform File Map"),
        ("B", "CSV Cohort Schema Mapping & Header Alias Dictionary"),
        ("C", "ColumnTransformer Preprocessing & 120-Tree Random Forest Tuning Summary"),
        ("D", "Normalized Gini Feature-Deficit XAI Weight Derivation"),
        ("E", "SQLAlchemy ORM Entity Dictionary (Users, Students, Cases, Logs, Settings)"),
        ("F", "Four-Tier RBAC Route Matrix & HTTP 403 Isolation Controls"),
        ("G", "Eight-Fixture Automated Test Verification Summary (test_app.py)"),
        ("H", "Cross-Platform Local Deployment Manual (Windows & macOS Portrait Guide)"),
    ]


def get_abstract_paragraphs():
    return [
        "Student attrition across higher education remains an urgent operational challenge requiring timely, supportive institutional intervention. Traditional manual monitoring relies heavily on fragmented departmental spreadsheets and semester-end detention notices compiled long after warning windows close. To bridge this detection gap, this project presents a full-stack, cross-platform AI-Based Prediction of Reasons for Student Dropout web system designed around automated early risk classification, Explainable AI (XAI) root-cause transparency, and structured counselling lifecycle tracking.",
        "At the predictive modeling tier, the system integrates Scikit-Learn ColumnTransformer preprocessing (StandardScaler normalization paired with drop-first OneHotEncoder encoding) feeding a calibrated 120-tree Random Forest ensemble alongside a scaled Logistic Regression baseline across six dynamic student telemetry attributes: lecture attendance percentage, internal sessional marks average, active backlog count, tuition fee settlement status, academic engagement index, and active semester. Empirical evaluation confirms 89.87 percent classification accuracy, 87.50 percent precision, 87.50 percent recall, 87.50 percent F1-score, and 96.77 percent ROC-AUC—outperforming Logistic Regression (88.53 percent accuracy, 96.45 percent ROC-AUC).",
        "To eliminate black-box predictions, a deterministic Gini feature-deficit attribution engine combines learned Random Forest feature importances (43.79 percent attendance, 21.23 percent marks, 15.89 percent backlogs, 11.08 percent engagement, 6.18 percent fee status, 1.84 percent semester) with administrator-configurable institutional warning thresholds so every flagged student receives ranked, human-readable cause cards summing cleanly to 100 percent.",
        "Built natively in Python Flask and SQLAlchemy ORM over local SQLite storage spanning 115 active student cohort profiles, the portal enforces strict four-tier Role-Based Access Control (Administrator, HOD/Guide, Faculty Mentor, and isolated Student self-view) powered by cross-platform PBKDF2-SHA256 hashing. Core modules include a header-alias CSV uploader, a five-stage Counselling Lifecycle Hub equipped with queue capacity overflow alerts, dynamic policy threshold re-scoring, single-click model retraining, immutable audit trails, and verified eight-test regression passing across Windows and macOS environments."
    ]


def build_toc_rows(st, pmap, chapters):
    starts, ends = pmap.get("starts", {}), pmap.get("ends", {})

    def rng(key):
        s = starts.get(key, "1")
        e = ends.get(key, s)
        return s if s == e else f"{s}-{e}"

    rows = [[Paragraph("Topic", st["th"]), Paragraph("Page no", st["th"])]]
    for title, key in [
        ("LIST OF TABLES", "LOT"),
        ("LIST OF FIGURES", "LOF"),
        ("LIST OF SYMBOLS / ABBREVIATIONS", "SYM"),
        ("LIST OF APPENDICES", "APPX"),
        ("ABSTRACT", "ABS"),
    ]:
        rows.append([Paragraph(title, st["toc_b"]), Paragraph(starts.get(key, "vii"), st["toc_pg"])])

    for ch in chapters:
        ck = f"CH_{ch['number']}"
        rows.append([Paragraph(ch.get("toc_title", ch["title"].replace(":", " :")), st["toc_b"]), Paragraph(rng(ck), st["toc_pg"])])
        for sec in ch["sections"]:
            rows.append([Paragraph(sec["title"], st["toc_s"]), Paragraph(rng(sec["id"]), st["toc_pg"])])
            for sub in sec.get("subsections", []):
                rows.append([Paragraph(sub["title"], st["toc_s"]), Paragraph(rng(sub["id"]), st["toc_pg"])])
                for ssub in sub.get("subsubsections", []):
                    rows.append([Paragraph(ssub["title"], st["toc_s"]), Paragraph(rng(ssub["id"]), st["toc_pg"])])

    rows.append([Paragraph("REFERENCES", st["toc_b"]), Paragraph(rng("REFS"), st["toc_pg"])])
    return rows


def build_lot_rows(st, pmap):
    rows = [[Paragraph("TABLE", st["th"]), Paragraph("TITLE", st["th_c"]), Paragraph("PAGE", st["th"])]]
    for num, cap, pg in pmap.get("tbls", []):
        clean_t = cap.split(" ", 2)[-1] if cap.lower().startswith("table ") else cap
        rows.append([Paragraph(num, st["td"]), Paragraph(clean_t, st["td"]), Paragraph(pg, st["td"])])
    return rows


def build_lof_rows(st, pmap):
    rows = [[Paragraph("FIGURE", st["th"]), Paragraph("TITLE", st["th_c"]), Paragraph("Page", st["th"])]]
    for num, cap, pg in pmap.get("figs", []):
        clean_t = cap.split(" ", 2)[-1] if cap.lower().startswith("figure ") else cap
        rows.append([Paragraph(num, st["td"]), Paragraph(clean_t, st["td"]), Paragraph(pg, st["td"])])
    return rows


def assemble_story(st, collector, prev_map, chapters, refs):
    story = []

    # ---- COVER (Page 1: NO header, NO page number at bottom, exact PDF #2 cover) ----
    story.append(Spacer(1, 0.35 * inch))
    story.append(Paragraph(TITLE_UPPER, st["cov_title"]))
    story.append(Spacer(1, 0.12 * inch))
    story.append(Paragraph("A Project Report", st["cov_rep"]))
    story.append(Paragraph("Submitted in partial fulfillment of the award of Degree of Bachelor of<br/>Technology in Computer Science and Engineering (AI &amp; ML)", st["cov_deg"]))
    story.append(Spacer(1, 0.1 * inch))
    story.append(scaled_image(LOGO_PATH, target_width_in=1.65, max_height_in=1.65))
    story.append(Spacer(1, 0.25 * inch))
    story.append(Paragraph("Submitted by", st["cov_lbl"]))
    for enr, nm in TEAM:
        story.append(Paragraph(f"Enrollment No : {enr}, {nm}", st["cov_stu"]))
    story.append(Spacer(1, 0.28 * inch))
    story.append(Paragraph("Under the supervision of", st["cov_lbl"]))
    story.append(Paragraph(f"<b>{SUPERVISOR}</b>", st["cov_uni"]))
    story.append(Spacer(1, 0.22 * inch))
    story.append(Paragraph("Department of Computer Science and Engineering", st["cov_uni"]))
    story.append(Paragraph("SANSKRITI UNIVERSITY, MATHURA, U.P November, 2026", st["cov_uni"]))

    # ---- PAGE ii: CERTIFICATE ----
    story.append(NextPageTemplate("front_nohdr"))
    story.append(PageBreak())
    story.append(scaled_image(BANNER_PATH, target_width_in=4.8, max_height_in=1.1))
    story.append(Paragraph("Department of Computer Science and Engineering", st["dept"]))
    story.append(Paragraph("CERTIFICATE", st["fh1"]))
    cert_p = (
        f"This is to certify that the work embodied in this project report entitled \u2018{TITLE_MIXED}\u2019 "
        f"being submitted by <b>Enrollment No: {TEAM[0][0]} {TEAM[0][1]}, Enrollment No: {TEAM[1][0]} {TEAM[1][1]}, "
        f"Enrollment No: {TEAM[2][0]} {TEAM[2][1]}, Enrollment No: {TEAM[3][0]} {TEAM[3][1]}</b> for partial fulfillment "
        f"of the requirement for the award of <b>Bachelor of Technology in Computer Science and Engineering (AI &amp; ML)</b> "
        f"to Sanskriti University, Mathura during the academic year <b>2026-2027</b> is a record of bonafide piece of work, "
        f"undertaken by them under the supervision of the undersigned."
    )
    story.append(Paragraph(cert_p, st["body"]))
    story.append(Spacer(1, 0.45 * inch))
    story.append(Paragraph("<b>Approved and Supervised by</b>", st["sig_r"]))
    story.append(Spacer(1, 0.18 * inch))
    story.append(Paragraph(f"<b>{SUPERVISOR}</b><br/>Assistant Professor, SOEIT", st["sig_r"]))
    story.append(Spacer(1, 0.35 * inch))
    story.append(Paragraph("<b>Dean, SOEIT</b>", st["sig_r"]))

    # ---- PAGE iii: DECLARATION ----
    story.append(PageBreak())
    story.append(scaled_image(BANNER_PATH, target_width_in=4.8, max_height_in=1.1))
    story.append(Paragraph("Department of Computer Science and Engineering", st["dept"]))
    story.append(Paragraph("DECLARATION", st["fh1"]))
    decl_p = (
        f"We <b>{TEAM[0][1]}, {TEAM[1][1]}, {TEAM[2][1]}, {TEAM[3][1]}</b> students of <b>Bachelor of Technology in Computer Science "
        f"and Engineering (AI &amp; ML), Session: 2026-27</b>, Sanskriti University, Mathura hereby declare that the work presented "
        f"in this project report entitled <b>\u201c{TITLE_MIXED}\u201d</b> is the outcome of our own bonafide work and is correct to the best "
        f"of our knowledge and this work has been undertaken taking care of Engineering Ethics. It contains no material previously "
        f"published or written by another person nor material which has been accepted for the award of any other degree or diploma "
        f"of the university or other institute of higher learning, except where due acknowledgment has been made in the text."
    )
    story.append(Paragraph(decl_p, st["body"]))
    story.append(Spacer(1, 0.25 * inch))
    for enr, nm in TEAM:
        story.append(Paragraph(f"Enrollment No: {enr}, {nm}", st["sig_l"]))
    story.append(Spacer(1, 0.22 * inch))
    story.append(Paragraph("Date: ----------", st["sig_r"]))

    # ---- PAGE iv: ACKNOWLEDGEMENT ----
    story.append(PageBreak())
    story.append(scaled_image(BANNER_PATH, target_width_in=4.8, max_height_in=1.1))
    story.append(Paragraph("ACKNOWLEDGEMENT", st["fh1"]))
    ack_p = (
        f"We would like to thank our Hon\u2019ble Chancellor, Hon\u2019ble Chief Executive Officer, Hon\u2019ble Vice Chancellor, "
        f"Respected Dean SOEIT and express our sincere gratitude and thanks towards our Project Supervisor <b>{SUPERVISOR}</b>. "
        f"It was only with his backing and support that we could complete the project. He provided us all sorts of help and corrected "
        f"us whenever we seemed to make mistakes. We have no such words to express our gratitude. We also thank our faculty mentors and "
        f"department coordinators for the support and help to do the work. Without their support we couldn\u2019t even start the work. "
        f"We acknowledge our dearest parents for being such a constant source of encouragement and moral support that helped us tremendously "
        f"in this aspect. We also declare to the best of our knowledge and belief that this work has not been submitted anywhere else."
    )
    story.append(Paragraph(ack_p, st["body"]))
    story.append(Spacer(1, 0.25 * inch))
    for enr, nm in TEAM:
        story.append(Paragraph(f"Enrollment No: {enr}, {nm}", st["sig_l"]))

    # ---- PAGES v-vi: TABLE OF CONTENTS (front_hdr STARTS HERE!) ----
    story.append(NextPageTemplate("front_hdr"))
    story.append(PageBreak())
    story.append(Paragraph("TABLE OF CONTENTS", st["fh1"]))
    toc_rows = build_toc_rows(st, prev_map, chapters)
    story.append(make_table(toc_rows, [5.15 * inch, 1.05 * inch], vpad=3, gray_header=False))

    # ---- PAGE vii: LIST OF TABLES ----
    story.append(PageBreak())
    story.append(Marker("FRONT_START", "LOT", collector=collector))
    story.append(Paragraph("LIST OF TABLES", st["fh1"]))
    story.append(make_table(build_lot_rows(st, prev_map), [0.85 * inch, 4.45 * inch, 0.90 * inch], vpad=4))
    story.append(Marker("FRONT_END", "LOT", collector=collector))

    # ---- PAGE viii: LIST OF FIGURES ----
    story.append(PageBreak())
    story.append(Marker("FRONT_START", "LOF", collector=collector))
    story.append(Paragraph("LIST OF FIGURES", st["fh1"]))
    story.append(make_table(build_lof_rows(st, prev_map), [0.85 * inch, 4.45 * inch, 0.90 * inch], vpad=3))
    story.append(Marker("FRONT_END", "LOF", collector=collector))

    # ---- PAGE ix: LIST OF SYMBOLS / ABBREVIATIONS ----
    story.append(PageBreak())
    story.append(Marker("FRONT_START", "SYM", collector=collector))
    story.append(Paragraph("LIST OF SYMBOLS / ABBREVIATIONS", st["fh1"]))
    sym_rows = [[Paragraph("SYMBOL", st["th_c"]), Paragraph("DESCRIPTION", st["th_c"])]]
    for s, desc in get_symbols():
        sym_rows.append([Paragraph(f"<b>{s}</b>", st["td_c"]), Paragraph(desc, st["td"])])
    story.append(make_table(sym_rows, [1.55 * inch, 4.65 * inch], vpad=4))
    story.append(Marker("FRONT_END", "SYM", collector=collector))

    # ---- PAGE x: LIST OF APPENDICES ----
    story.append(PageBreak())
    story.append(Marker("FRONT_START", "APPX", collector=collector))
    story.append(Paragraph("LIST OF APPENDICES", st["fh1"]))
    ap_rows = [[Paragraph("APPENDIX", st["th_c"]), Paragraph("TITLE", st["th_c"])]]
    for code, title in get_appendices_index():
        ap_rows.append([Paragraph(code, st["td_c"]), Paragraph(title, st["td"])])
    story.append(make_table(ap_rows, [1.20 * inch, 5.00 * inch], vpad=6))
    story.append(Marker("FRONT_END", "APPX", collector=collector))

    # ---- PAGE xi: ABSTRACT ----
    story.append(PageBreak())
    story.append(Marker("FRONT_START", "ABS", collector=collector))
    story.append(Paragraph("ABSTRACT", st["fh1"]))
    for p in get_abstract_paragraphs():
        story.append(Paragraph(p, st["body"]))
    story.append(Marker("FRONT_END", "ABS", collector=collector))

    # ---- BODY CHAPTERS 1..5 (Arabic page 1 starts!) ----
    story.append(NextPageTemplate("body"))
    story.append(PageBreak())
    story.append(Marker("BODY_START", "BODY", collector=collector))

    def emit_figure(fig):
        story.append(Spacer(1, 6))
        story.append(Marker("FIG", f"FIG_{fig['num']}", num=fig["num"], title=fig["caption"], collector=collector))
        story.append(scaled_image(fig["path"], target_width_in=fig.get("width_in", 5.8), max_height_in=6.8))
        story.append(Paragraph(fig["caption"], st["cap_fig"]))

    def emit_table(tbl):
        story.append(Marker("TBL", f"TBL_{tbl['num']}", num=tbl["num"], title=tbl["caption"], collector=collector))
        story.append(Paragraph(tbl["caption"], st["cap_tbl"]))
        rows = [[Paragraph(h, st["th"]) for h in tbl["headers"]]]
        for r in tbl["rows"]:
            rows.append([Paragraph(str(c).replace("\n", "<br/>"), st["td"]) for c in r])
        ncols = len(tbl["headers"])
        w = 6.20 * inch
        if ncols == 2:
            cw = [1.80 * inch, 4.40 * inch]
        elif ncols == 3:
            cw = [1.55 * inch, 2.25 * inch, 2.40 * inch]
        elif ncols == 4:
            cw = [1.45 * inch, 1.85 * inch, 1.75 * inch, 1.15 * inch]
        elif ncols == 5:
            cw = [1.10 * inch, 1.15 * inch, 1.15 * inch, 1.40 * inch, 1.40 * inch]
        else:
            cw = [w / ncols] * ncols
        story.append(make_table(rows, cw, vpad=4))
        story.append(Spacer(1, 8))

    def emit_equations(eqs):
        for expr, num in eqs:
            t = Table([[Paragraph(expr, st["eq"]), Paragraph(num, st["eq_no"])]], colWidths=[5.35 * inch, 0.85 * inch])
            t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3)]))
            story.append(t)

    def emit_block(node, heading_style):
        story.append(Marker("SEC_START", node["id"], collector=collector))
        story.append(Paragraph(node["title"], heading_style))
        for p in node.get("paragraphs", []):
            story.append(Paragraph(p, st["body"]))
        if "equations" in node:
            emit_equations(node["equations"])
        for p in node.get("paragraphs_after", []):
            story.append(Paragraph(p, st["body"]))
        for b in node.get("bullets", []):
            story.append(Paragraph(f"\u2022 &nbsp; {b}", st["bullet"]))
        if "figure" in node:
            emit_figure(node["figure"])
        for fg in node.get("figures", []):
            emit_figure(fg)
        if "table" in node:
            emit_table(node["table"])
        for sub in node.get("subsections", []):
            emit_block(sub, st["h3"])
        for ssub in node.get("subsubsections", []):
            emit_block(ssub, st["h4"])
        story.append(Marker("SEC_END", node["id"], collector=collector))

    for idx, ch in enumerate(chapters):
        if idx > 0:
            story.append(PageBreak())
        ck = f"CH_{ch['number']}"
        story.append(Marker("CH_START", ck, collector=collector))
        story.append(Paragraph(ch["title"], st["ch"]))
        for p in ch.get("intro", []):
            story.append(Paragraph(p, st["body"]))
        for sec in ch["sections"]:
            emit_block(sec, st["h2"])
        story.append(Marker("CH_END", ck, collector=collector))

    # ---- REFERENCES ----
    story.append(PageBreak())
    story.append(Marker("CH_START", "REFS", collector=collector))
    story.append(Paragraph("REFERENCES", st["ch"]))
    for r in refs:
        story.append(Paragraph(r, st["ref"]))
    story.append(Marker("CH_END", "REFS", collector=collector))

    return story


def run_pdf_pass(out_path, prev_map, chapters, refs):
    collector = {"starts": {}, "ends": {}, "figs": [], "tbls": []}
    W, H = A4
    frame = Frame(72, 56, W - 144, H - 114, leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
    doc = GroupFinalDocTemplate(out_path, collector, pagesize=A4)
    doc.addPageTemplates([
        PageTemplate(id="cover", frames=[frame], onPage=make_onpage("cover", doc)),
        PageTemplate(id="front_nohdr", frames=[frame], onPage=make_onpage("front_nohdr", doc)),
        PageTemplate(id="front_hdr", frames=[frame], onPage=make_onpage("front_hdr", doc)),
        PageTemplate(id="body", frames=[frame], onPage=make_onpage("body", doc)),
    ])
    doc.build(assemble_story(get_styles(), collector, prev_map, chapters, refs))
    return collector


# ================= DOCX MIRROR BUILDER =================
def set_borders(table):
    tblPr = table._tbl.tblPr
    tblPr.append(parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        '<w:top w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
        '<w:left w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
        '<w:bottom w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
        '<w:right w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
        '<w:insideH w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
        '<w:insideV w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
        '</w:tblBorders>'
    ))


def add_page_field(run):
    for xml in [
        r'<w:fldChar %s w:fldCharType="begin"/>' % nsdecls("w"),
        r'<w:instrText %s xml:space="preserve"> PAGE </w:instrText>' % nsdecls("w"),
        r'<w:fldChar %s w:fldCharType="separate"/>' % nsdecls("w"),
        r'<w:fldChar %s w:fldCharType="end"/>' % nsdecls("w"),
    ]:
        run._r.append(parse_xml(xml))


def set_sec_pgfmt(section, fmt="lowerRoman", start=None):
    pg = OxmlElement("w:pgNumType")
    pg.set(qn("w:fmt"), fmt)
    if start is not None:
        pg.set(qn("w:start"), str(start))
    section._sectPr.append(pg)


def build_docx(out_path, pmap, chapters, refs):
    doc = Document()
    doc.styles["Normal"].font.name = "Times New Roman"
    doc.styles["Normal"].font.size = Pt(12)

    def cfg_sec(s):
        s.page_width = Mm(210)
        s.page_height = Mm(297)
        s.top_margin = Inches(0.85)
        s.bottom_margin = Inches(0.85)
        s.left_margin = Inches(1.0)
        s.right_margin = Inches(1.0)

    def add_p(txt, sz=12, bold=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY, after=8, before=0, sp=1.45):
        p = doc.add_paragraph()
        p.alignment = align
        p.paragraph_format.space_before = Pt(before)
        p.paragraph_format.space_after = Pt(after)
        p.paragraph_format.line_spacing = sp
        r = p.add_run(txt)
        r.font.name = "Times New Roman"
        r.font.size = Pt(sz)
        r.bold = bold
        return p

    def add_img(path, w=5.8):
        full = path if os.path.isabs(path) else os.path.join(BASE_DIR, path)
        if os.path.exists(full):
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.add_run().add_picture(full, width=Inches(w))

    # Section 0: Cover + ii..iv
    s0 = doc.sections[0]
    cfg_sec(s0)
    s0.different_first_page_header_footer = True
    set_sec_pgfmt(s0, "lowerRoman", start=1)
    fp = s0.footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    fr = fp.add_run()
    fr.font.name = "Times New Roman"
    fr.font.size = Pt(11)
    add_page_field(fr)

    add_p(TITLE_UPPER, sz=20, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, before=18, after=14, sp=1.15)
    add_p("A Project Report", sz=14, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, after=10, sp=1.15)
    add_p("Submitted in partial fulfillment of the award of Degree of Bachelor of Technology in Computer Science and Engineering (AI & ML)", sz=12, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, after=14, sp=1.2)
    add_img(LOGO_PATH, w=1.65)
    add_p("Submitted by", sz=12, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, before=14, after=6, sp=1.15)
    for enr, nm in TEAM:
        add_p(f"Enrollment No : {enr}, {nm}", sz=11.5, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, after=3, sp=1.15)
    add_p("Under the supervision of", sz=12, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, before=14, after=4, sp=1.15)
    add_p(SUPERVISOR, sz=12, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, after=14, sp=1.15)
    add_p("Department of Computer Science and Engineering", sz=12, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, after=4, sp=1.15)
    add_p("SANSKRITI UNIVERSITY, MATHURA, U.P November, 2026", sz=12, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, after=4, sp=1.15)

    # Certificate
    doc.add_page_break()
    add_img(BANNER_PATH, w=4.8)
    add_p("Department of Computer Science and Engineering", sz=12.5, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, before=8, after=8, sp=1.15)
    add_p("CERTIFICATE", sz=14, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, after=12, sp=1.15)
    add_p(
        f"This is to certify that the work embodied in this project report entitled \u2018{TITLE_MIXED}\u2019 "
        f"being submitted by Enrollment No: {TEAM[0][0]} {TEAM[0][1]}, Enrollment No: {TEAM[1][0]} {TEAM[1][1]}, "
        f"Enrollment No: {TEAM[2][0]} {TEAM[2][1]}, Enrollment No: {TEAM[3][0]} {TEAM[3][1]} for partial fulfillment "
        f"of the requirement for the award of Bachelor of Technology in Computer Science and Engineering (AI & ML) "
        f"to Sanskriti University, Mathura during the academic year 2026-2027 is a record of bonafide piece of work, "
        f"undertaken by them under the supervision of the undersigned.", sz=12, after=24, sp=1.5
    )
    add_p(f"Approved and Supervised by\n{SUPERVISOR}\nAssistant Professor, SOEIT", sz=12, bold=True, align=WD_ALIGN_PARAGRAPH.RIGHT, after=22, sp=1.25)
    add_p("Dean, SOEIT", sz=12, bold=True, align=WD_ALIGN_PARAGRAPH.RIGHT, after=8)

    # Declaration
    doc.add_page_break()
    add_img(BANNER_PATH, w=4.8)
    add_p("Department of Computer Science and Engineering", sz=12.5, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, before=8, after=8, sp=1.15)
    add_p("DECLARATION", sz=14, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, after=12, sp=1.15)
    add_p(
        f"We {TEAM[0][1]}, {TEAM[1][1]}, {TEAM[2][1]}, {TEAM[3][1]} students of Bachelor of Technology in Computer Science "
        f"and Engineering (AI & ML), Session: 2026-27, Sanskriti University, Mathura hereby declare that the work presented "
        f"in this project report entitled \u201c{TITLE_MIXED}\u201d is the outcome of our own bonafide work and is correct to the best "
        f"of our knowledge and this work has been undertaken taking care of Engineering Ethics. It contains no material previously "
        f"published or written by another person nor material which has been accepted for the award of any other degree or diploma "
        f"of the university or other institute of higher learning, except where due acknowledgment has been made in the text.", sz=12, after=16, sp=1.5
    )
    for enr, nm in TEAM:
        add_p(f"Enrollment No: {enr}, {nm}", sz=11.5, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, after=4, sp=1.15)
    add_p("Date: ----------", sz=12, align=WD_ALIGN_PARAGRAPH.RIGHT, before=16, after=4)

    # Acknowledgement
    doc.add_page_break()
    add_img(BANNER_PATH, w=4.8)
    add_p("ACKNOWLEDGEMENT", sz=14, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, before=10, after=12, sp=1.15)
    add_p(
        f"We would like to thank our Hon\u2019ble Chancellor, Hon\u2019ble Chief Executive Officer, Hon\u2019ble Vice Chancellor, "
        f"Respected Dean SOEIT and express our sincere gratitude and thanks towards our Project Supervisor {SUPERVISOR}. "
        f"It was only with his backing and support that we could complete the project. We acknowledge our dearest parents for being "
        f"such a constant source of encouragement and moral support that helped us tremendously. We also declare to the best of our "
        f"knowledge and belief that this work has not been submitted anywhere else.", sz=12, after=18, sp=1.5
    )
    for enr, nm in TEAM:
        add_p(f"Enrollment No: {enr}, {nm}", sz=11.5, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, after=4, sp=1.15)

    # Section 1: TOC..Abstract (top-left Sanskriti University, Mathura + roman v..xi)
    s1 = doc.add_section()
    cfg_sec(s1)
    s1.header.is_linked_to_previous = False
    s1.footer.is_linked_to_previous = False
    set_sec_pgfmt(s1, "lowerRoman", start=5)
    hp1 = s1.header.paragraphs[0]
    hp1.alignment = WD_ALIGN_PARAGRAPH.LEFT
    hr1 = hp1.add_run("Sanskriti University, Mathura")
    hr1.font.name = "Times New Roman"
    hr1.font.size = Pt(10.5)
    fp1 = s1.footer.paragraphs[0]
    fp1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    fr1 = fp1.add_run()
    fr1.font.name = "Times New Roman"
    fr1.font.size = Pt(11)
    add_page_field(fr1)

    def add_docx_tbl(headers, rows_data, bold_col0=False):
        t = doc.add_table(rows=1, cols=len(headers))
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        set_borders(t)
        for j, h in enumerate(headers):
            r = t.rows[0].cells[j].paragraphs[0].add_run(h)
            r.bold = True
            r.font.name = "Times New Roman"
            r.font.size = Pt(10.5)
        for row_d in rows_data:
            row = t.add_row()
            for j, val in enumerate(row_d):
                r = row.cells[j].paragraphs[0].add_run(str(val))
                r.font.name = "Times New Roman"
                r.font.size = Pt(10.5)
                if bold_col0 and j == 0:
                    r.bold = True
        add_p("", sz=6, after=4, sp=1.0)

    starts, ends = pmap["starts"], pmap["ends"]

    def rng(k):
        s = starts.get(k, "1")
        e = ends.get(k, s)
        return s if s == e else f"{s}-{e}"

    add_p("TABLE OF CONTENTS", sz=14, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, after=10)
    toc_d = [
        ("LIST OF TABLES", starts.get("LOT", "vii")),
        ("LIST OF FIGURES", starts.get("LOF", "viii")),
        ("LIST OF SYMBOLS / ABBREVIATIONS", starts.get("SYM", "ix")),
        ("LIST OF APPENDICES", starts.get("APPX", "x")),
        ("ABSTRACT", starts.get("ABS", "xi")),
    ]
    for ch in chapters:
        toc_d.append((ch.get("toc_title", ch["title"].replace(":", " :")), rng(f"CH_{ch['number']}")))
        for sec in ch["sections"]:
            toc_d.append((sec["title"], rng(sec["id"])))
            for sub in sec.get("subsections", []):
                toc_d.append((sub["title"], rng(sub["id"])))
                for ssub in sub.get("subsubsections", []):
                    toc_d.append((ssub["title"], rng(ssub["id"])))
    toc_d.append(("REFERENCES", rng("REFS")))
    add_docx_tbl(["Topic", "Page no"], toc_d)

    doc.add_page_break()
    add_p("LIST OF TABLES", sz=14, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, after=10)
    add_docx_tbl(["TABLE", "TITLE", "PAGE"], [(n, c, p) for n, c, p in pmap["tbls"]])

    doc.add_page_break()
    add_p("LIST OF FIGURES", sz=14, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, after=10)
    add_docx_tbl(["FIGURE", "TITLE", "Page"], [(n, c, p) for n, c, p in pmap["figs"]])

    doc.add_page_break()
    add_p("LIST OF SYMBOLS / ABBREVIATIONS", sz=14, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, after=10)
    add_docx_tbl(["SYMBOL", "DESCRIPTION"], get_symbols(), bold_col0=True)

    doc.add_page_break()
    add_p("LIST OF APPENDICES", sz=14, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, after=10)
    add_docx_tbl(["APPENDIX", "TITLE"], get_appendices_index())

    doc.add_page_break()
    add_p("ABSTRACT", sz=14, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, after=10)
    for p in get_abstract_paragraphs():
        add_p(p, sz=12, after=10, sp=1.45)

    # Section 2: Body Chapters 1..5 + Refs starting Arabic 1
    s2 = doc.add_section()
    cfg_sec(s2)
    s2.header.is_linked_to_previous = False
    s2.footer.is_linked_to_previous = False
    set_sec_pgfmt(s2, "decimal", start=1)
    hp2 = s2.header.paragraphs[0]
    hp2.alignment = WD_ALIGN_PARAGRAPH.LEFT
    hr2 = hp2.add_run("Sanskriti University, Mathura")
    hr2.font.name = "Times New Roman"
    hr2.font.size = Pt(10.5)
    fp2 = s2.footer.paragraphs[0]
    fp2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    fr2 = fp2.add_run()
    fr2.font.name = "Times New Roman"
    fr2.font.size = Pt(11)
    add_page_field(fr2)

    def emit_docx_node(node, sz_h):
        add_p(node["title"], sz=sz_h, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, before=10, after=6, sp=1.15)
        for p in node.get("paragraphs", []):
            add_p(p, sz=12, after=8, sp=1.45)
        for expr, num in node.get("equations", []):
            add_p(f"{expr}    {num}", sz=11.5, align=WD_ALIGN_PARAGRAPH.CENTER, after=6, sp=1.2)
        for p in node.get("paragraphs_after", []):
            add_p(p, sz=12, after=8, sp=1.45)
        for b in node.get("bullets", []):
            add_p(f"\u2022 {b}", sz=12, after=5, sp=1.35)
        if "figure" in node:
            fg = node["figure"]
            add_img(fg["path"], w=fg.get("width_in", 5.8))
            add_p(fg["caption"], sz=11, align=WD_ALIGN_PARAGRAPH.CENTER, before=4, after=10, sp=1.15)
        for fg in node.get("figures", []):
            add_img(fg["path"], w=fg.get("width_in", 5.8))
            add_p(fg["caption"], sz=11, align=WD_ALIGN_PARAGRAPH.CENTER, before=4, after=10, sp=1.15)
        if "table" in node:
            tb = node["table"]
            add_p(tb["caption"], sz=11, align=WD_ALIGN_PARAGRAPH.CENTER, before=6, after=4, sp=1.15)
            add_docx_tbl(tb["headers"], tb["rows"])
        for sub in node.get("subsections", []):
            emit_docx_node(sub, 12)
        for ssub in node.get("subsubsections", []):
            emit_docx_node(ssub, 12)

    for idx, ch in enumerate(chapters):
        if idx > 0:
            doc.add_page_break()
        add_p(ch["title"], sz=15, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, before=4, after=12, sp=1.15)
        for p in ch.get("intro", []):
            add_p(p, sz=12, after=8, sp=1.45)
        for sec in ch["sections"]:
            emit_docx_node(sec, 13)

    doc.add_page_break()
    add_p("REFERENCES", sz=15, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, before=4, after=12, sp=1.15)
    for r in refs:
        add_p(r, sz=11, after=6, sp=1.3)

    doc.save(out_path)


def generate_group_final():
    chapters, refs = get_chapters()
    chapters, refs = enrich_group_final(chapters, refs)
    empty = {"starts": {}, "ends": {}, "figs": [], "tbls": []}
    p1 = run_pdf_pass(PDF_OUT, empty, chapters, refs)
    p2 = run_pdf_pass(PDF_OUT, p1, chapters, refs)
    if p2["starts"] != p1["starts"]:
        p2 = run_pdf_pass(PDF_OUT, p2, chapters, refs)

    build_docx(DOCX_OUT, p2, chapters, refs)

    for src in (PDF_OUT, DOCX_OUT):
        bn = os.path.basename(src)
        dl_dst = os.path.join(DOWNLOADS_DIR, bn)
        try:
            shutil.copy2(src, dl_dst)
        except PermissionError:
            alt_bn = bn.replace(".pdf", "_updated.pdf").replace(".docx", "_updated.docx")
            shutil.copy2(src, os.path.join(DOWNLOADS_DIR, alt_bn))
            print(f"Downloads file locked by viewer; wrote updated copy to: {alt_bn}")
        if os.path.isdir(ARTIFACTS_DIR):
            try:
                shutil.copy2(src, os.path.join(ARTIFACTS_DIR, bn))
            except PermissionError:
                pass

    print("PDF generated:", PDF_OUT, os.path.getsize(PDF_OUT))
    print("DOCX generated:", DOCX_OUT, os.path.getsize(DOCX_OUT))
    print("Tracked TOC entries:", len(p2["starts"]), "Figures:", len(p2["figs"]), "Tables:", len(p2["tbls"]))


if __name__ == "__main__":
    generate_group_final()
