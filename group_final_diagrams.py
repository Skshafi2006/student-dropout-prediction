# -*- coding: utf-8 -*-
"""Generates Group Final report diagrams matching PDF #2 visual style for Dropout Prediction."""
import os
from PIL import Image, ImageDraw, ImageFont

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(BASE_DIR, "static", "images", "diagrams")
os.makedirs(OUT_DIR, exist_ok=True)

FONT_SANS = r"C:\Windows\Fonts\arial.ttf"
FONT_SANS_BD = r"C:\Windows\Fonts\arialbd.ttf"

def fnt(path, size):
    try:
        return ImageFont.truetype(path, size)
    except Exception:
        return ImageFont.load_default()

def draw_centered(d, box, text, font, fill="#1A202C", spacing=5):
    x0, y0, x1, y1 = box
    cx = (x0 + x1) // 2
    cy = (y0 + y1) // 2
    lines = text.split("\n")
    heights = []
    for ln in lines:
        bb = d.textbbox((0, 0), ln, font=font)
        heights.append(bb[3] - bb[1])
    total_h = sum(heights) + spacing * max(0, len(lines) - 1)
    y = cy - total_h // 2
    for idx, ln in enumerate(lines):
        bb = d.textbbox((0, 0), ln, font=font)
        w = bb[2] - bb[0]
        d.text((cx - w // 2, y), ln, font=font, fill=fill)
        y += heights[idx] + spacing

def draw_arrow(d, x1, y1, x2, y2, fill="#2D3748", width=3):
    d.line([(x1, y1), (x2, y2)], fill=fill, width=width)
    import math
    ang = math.atan2(y2 - y1, x2 - x1)
    ahl = 12
    a1 = ang + math.pi * 0.82
    a2 = ang - math.pi * 0.82
    d.polygon([
        (x2, y2),
        (int(x2 + ahl * math.cos(a1)), int(y2 + ahl * math.sin(a1))),
        (int(x2 + ahl * math.cos(a2)), int(y2 + ahl * math.sin(a2)))
    ], fill=fill)

def build_fig_1_1():
    W, H = 1500, 260
    im = Image.new("RGB", (W, H), "#FFFFFF")
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([20, 20, W - 20, H - 20], radius=12, fill="#FAFAFA", outline="#CBD5E0", width=2)
    boxes = [
        (45, "#EBF8FF", "#2B6CB0", "Student Data\nIngestion\n(Form / CSV)"),
        (335, "#E2F0E8", "#2F855A", "Alias Mapping\n& Pipeline\nPreprocessing"),
        (625, "#FEFCBF", "#B7791F", "120-Tree RF\nClassification\n& Scoring"),
        (915, "#E9D8FD", "#6B46C1", "Gini Deficit\nXAI Reason\nCards (100%)"),
        (1205, "#FED7D7", "#C53030", "5-Stage\nCounselling\n& Follow-Up")
    ]
    bw, bh, y0 = 245, 130, 52
    for x0, bg, bd, txt in boxes:
        d.rounded_rectangle([x0, y0, x0 + bw, y0 + bh], radius=10, fill=bg, outline=bd, width=3)
        draw_centered(d, (x0, y0, x0 + bw, y0 + bh), txt, fnt(FONT_SANS_BD, 18), "#1A202C")
    for x0 in [290, 580, 870, 1160]:
        draw_arrow(d, x0 + 4, y0 + bh // 2, x0 + 41, y0 + bh // 2, "#2B6CB0", 4)
    draw_centered(d, (40, 195, W - 40, 232), "End-to-End Block Framework of AI-Based Student Dropout Prediction & Retention Platform", fnt(FONT_SANS_BD, 16), "#2D3748")
    p = os.path.join(OUT_DIR, "gf_fig_1_1_framework.png")
    im.save(p, quality=95)
    return p

def build_fig_3_1_training():
    W, H = 1100, 1080
    im = Image.new("RGB", (W, H), "#FFFFFF")
    d = ImageDraw.Draw(im)
    # Oval Start
    d.rounded_rectangle([390, 35, 710, 95], radius=28, fill="#1E3A2F")
    draw_centered(d, (390, 35, 710, 95), "Start (Model Training / Retrain)", fnt(FONT_SANS_BD, 18), "#FFFFFF")
    draw_arrow(d, 550, 95, 550, 145)

    # Box 1
    d.rounded_rectangle([290, 145, 810, 225], radius=10, fill="#EBF8FF", outline="#2B6CB0", width=3)
    draw_centered(d, (290, 145, 810, 225), "Load Historical Labeled Student Dataset\n(6 Core Predictors + Target Label)", fnt(FONT_SANS, 18), "#1A202C")
    draw_arrow(d, 550, 225, 550, 275)

    # Diamond: Schema Valid?
    pts1 = [(550, 275), (750, 355), (550, 435), (350, 355)]
    d.polygon(pts1, fill="#FEFCBF", outline="#B7791F", width=3)
    draw_centered(d, (410, 305, 690, 405), "Required Columns\n& Labels Valid?", fnt(FONT_SANS_BD, 17), "#744210")

    draw_arrow(d, 750, 355, 855, 355, "#C53030", 3)
    d.text((775, 328), "No", font=fnt(FONT_SANS_BD, 16), fill="#C53030")
    d.rounded_rectangle([855, 310, 1070, 400], radius=10, fill="#FED7D7", outline="#C53030", width=3)
    draw_centered(d, (855, 310, 1070, 400), "Abort & Flash\nSchema Error", fnt(FONT_SANS_BD, 16), "#742A2A")

    draw_arrow(d, 550, 435, 550, 485, "#2F855A", 3)
    d.text((565, 448), "Yes", font=fnt(FONT_SANS_BD, 16), fill="#2F855A")

    # Preprocessing Box
    d.rounded_rectangle([260, 485, 840, 575], radius=10, fill="#E6FFFA", outline="#2C7A7B", width=3)
    draw_centered(d, (260, 485, 840, 575), "ColumnTransformer Preprocessing:\nStandardScaler (Numeric) + OneHotEncoder (Fee Status)", fnt(FONT_SANS, 17), "#1A202C")
    draw_arrow(d, 550, 575, 550, 625)

    # Parallel Model Fits
    d.rounded_rectangle([120, 625, 510, 725], radius=10, fill="#E2F0E8", outline="#2F855A", width=3)
    draw_centered(d, (120, 625, 510, 725), "Fit 120-Tree Random Forest\n(max_depth=8, min_split=5)", fnt(FONT_SANS_BD, 17), "#1A202C")
    d.rounded_rectangle([590, 625, 980, 725], radius=10, fill="#E9D8FD", outline="#6B46C1", width=3)
    draw_centered(d, (590, 625, 980, 725), "Fit Logistic Regression\nBaseline (max_iter=500)", fnt(FONT_SANS_BD, 17), "#1A202C")
    d.line([(315, 600), (785, 600)], fill="#2D3748", width=3)
    draw_arrow(d, 315, 600, 315, 625)
    draw_arrow(d, 785, 600, 785, 625)

    d.line([(315, 725), (315, 755)], fill="#2D3748", width=3)
    d.line([(785, 725), (785, 755)], fill="#2D3748", width=3)
    d.line([(315, 755), (785, 755)], fill="#2D3748", width=3)
    draw_arrow(d, 550, 755, 550, 800)

    # Evaluation & Serialization
    d.rounded_rectangle([240, 800, 860, 890], radius=10, fill="#FEFCBF", outline="#B7791F", width=3)
    draw_centered(d, (240, 800, 860, 890), "Compute Accuracy (89.87%), ROC-AUC (96.77%) & Gini Weights\nSerialize Models Bundle -> models/dropout_models.pkl", fnt(FONT_SANS, 17), "#1A202C")
    draw_arrow(d, 550, 890, 550, 945)

    d.rounded_rectangle([410, 945, 690, 1005], radius=28, fill="#1E3A2F")
    draw_centered(d, (410, 945, 690, 1005), "End Training Phase", fnt(FONT_SANS_BD, 18), "#FFFFFF")

    p = os.path.join(OUT_DIR, "gf_fig_3_1_training.png")
    im.save(p, quality=95)
    return p

def build_fig_3_2_inference():
    W, H = 1100, 1140
    im = Image.new("RGB", (W, H), "#FFFFFF")
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([390, 30, 710, 90], radius=28, fill="#1E3A2F")
    draw_centered(d, (390, 30, 710, 90), "Start (Live Prediction & Intake)", fnt(FONT_SANS_BD, 18), "#FFFFFF")
    draw_arrow(d, 550, 90, 550, 140)

    d.rounded_rectangle([260, 140, 840, 220], radius=10, fill="#EBF8FF", outline="#2B6CB0", width=3)
    draw_centered(d, (260, 140, 840, 220), "Ingest Single Form or Departmental CSV Roster", fnt(FONT_SANS_BD, 18), "#1A202C")
    draw_arrow(d, 550, 220, 550, 270)

    d.rounded_rectangle([260, 270, 840, 355], radius=10, fill="#E6FFFA", outline="#2C7A7B", width=3)
    draw_centered(d, (260, 270, 840, 355), "Header Alias Normalization & Domain Clamping\n(enrollment, reg_no -> enrollment_no; coerce numeric)", fnt(FONT_SANS, 17), "#1A202C")
    draw_arrow(d, 550, 355, 550, 405)

    d.rounded_rectangle([260, 405, 840, 490], radius=10, fill="#FEFCBF", outline="#B7791F", width=3)
    draw_centered(d, (260, 405, 840, 490), "Execute RF Inference Pipeline + Gini XAI Attributor\nProduce Probability [0-100%] & 100% Cause Weights", fnt(FONT_SANS, 17), "#1A202C")
    draw_arrow(d, 550, 490, 550, 540)

    pts = [(550, 540), (760, 625), (550, 710), (340, 625)]
    d.polygon(pts, fill="#FEF3C7", outline="#B7791F", width=3)
    draw_centered(d, (410, 570, 690, 680), "At-Risk Cutoff or\nDeficit Breach?", fnt(FONT_SANS_BD, 17), "#744210")

    # Left: No -> Low Risk
    draw_line_seg_arrow = lambda: None
    d.line([(340, 625), (200, 625)], fill="#2F855A", width=3)
    draw_arrow(d, 200, 625, 200, 750, "#2F855A", 3)
    d.text((240, 598), "No (Safe)", font=fnt(FONT_SANS_BD, 16), fill="#2F855A")
    d.rounded_rectangle([55, 750, 365, 845], radius=10, fill="#C6F6D5", outline="#2F855A", width=3)
    draw_centered(d, (55, 750, 365, 845), "Assign Low Risk Tier\n& Self-Portal Scorecard", fnt(FONT_SANS_BD, 16), "#1A202C")

    # Right: Yes -> Counselling Hub
    d.line([(760, 625), (890, 625)], fill="#C53030", width=3)
    draw_arrow(d, 890, 625, 890, 750, "#C53030", 3)
    d.text((778, 598), "Yes (At Risk)", font=fnt(FONT_SANS_BD, 16), fill="#C53030")
    d.rounded_rectangle([720, 750, 1055, 845], radius=10, fill="#BEE3F8", outline="#2B6CB0", width=3)
    draw_centered(d, (720, 750, 1055, 845), "Route to 5-Stage Hub\n& Check Stage Capacity", fnt(FONT_SANS_BD, 16), "#1A202C")

    d.line([(200, 845), (200, 895)], fill="#2D3748", width=3)
    d.line([(890, 845), (890, 895)], fill="#2D3748", width=3)
    d.line([(200, 895), (890, 895)], fill="#2D3748", width=3)
    draw_arrow(d, 550, 895, 550, 935)

    d.rounded_rectangle([240, 935, 860, 1015], radius=10, fill="#E9D8FD", outline="#6B46C1", width=3)
    draw_centered(d, (240, 935, 860, 1015), "Persist SQLite Record, CounsellingCase & Forensic AuditLog", fnt(FONT_SANS_BD, 17), "#1A202C")
    draw_arrow(d, 550, 1015, 550, 1055)

    d.rounded_rectangle([410, 1055, 690, 1110], radius=28, fill="#1E3A2F")
    draw_centered(d, (410, 1055, 690, 1110), "End Request Lifecycle", fnt(FONT_SANS_BD, 18), "#FFFFFF")

    p = os.path.join(OUT_DIR, "gf_fig_3_2_inference.png")
    im.save(p, quality=95)
    return p

def build_fig_3_3_reason_decomp():
    W, H = 1480, 480
    im = Image.new("RGB", (W, H), "#FFFFFF")
    d = ImageDraw.Draw(im)
    d.text((310, 20), "Normalized Gini Feature-Deficit XAI Attribution Pipeline (Sum = 100%)", font=fnt(FONT_SANS_BD, 24), fill="#1A202C")
    d.line([(60, 62), (1420, 62)], fill="#CBD5E0", width=2)

    cols = [
        (50, "Input Telemetry\n& Rules", "#EBF8FF", "#2B6CB0",
         "• Attendance: 52%\n• Marks Avg: 36%\n• Backlogs: 4\n• Fee Status: Due\n• Engage: 38"),
        (410, "Global Gini Weights\n(120-Tree RF)", "#FEFCBF", "#B7791F",
         "• Attendance: 43.79%\n• Marks: 21.23%\n• Backlogs: 15.89%\n• Engage: 11.08%\n• Fees: 6.18%"),
        (770, "Threshold Deficit\nSeverity Multiplier", "#E2F0E8", "#2F855A",
         "• Att Gap vs 75%\n• Marks Gap vs 55%\n• Backlogs vs 1\n• Fee = Due Weight\n• LMS Gap vs 40"),
        (1130, "Normalized XAI\nReason Card", "#E9D8FD", "#6B46C1",
         "• Attendance: 47%\n• Internal Marks: 24%\n• Backlogs: 21%\n• Fee Stress: 8%\n• TOTAL = 100%")
    ]
    bw, bh, y0 = 300, 340, 95
    for x0, title, bg, bd, body in cols:
        d.rounded_rectangle([x0, y0, x0 + bw, y0 + bh], radius=12, fill=bg, outline=bd, width=3)
        d.rounded_rectangle([x0 + 10, y0 + 10, x0 + bw - 10, y0 + 75], radius=8, fill=bd)
        draw_centered(d, (x0 + 10, y0 + 10, x0 + bw - 10, y0 + 75), title, fnt(FONT_SANS_BD, 17), "#FFFFFF")
        d.text((x0 + 22, y0 + 98), body, font=fnt(FONT_SANS, 18), fill="#1A202C", spacing=12)

    for ax in [350, 710, 1070]:
        draw_arrow(d, ax + 5, y0 + bh // 2, ax + 55, y0 + bh // 2, "#2D3748", 4)

    p = os.path.join(OUT_DIR, "gf_fig_3_3_reason_decomp.png")
    im.save(p, quality=95)
    return p

def build_fig_2_1_gini():
    W, H = 1400, 640
    im = Image.new("RGB", (W, H), "#FFFFFF")
    d = ImageDraw.Draw(im)
    d.text((250, 24), "Empirical Gini Feature Importances Extracted from 120-Tree Random Forest", font=fnt(FONT_SANS_BD, 24), fill="#1A202C")
    d.line([(60, 72), (1340, 72)], fill="#CBD5E0", width=2)

    items = [
        ("Attendance Percentage", 43.79, "#2B6CB0"),
        ("Internal Marks Average", 21.23, "#2F855A"),
        ("Active Backlog Count", 15.89, "#B7791F"),
        ("Engagement Score (LMS)", 11.08, "#6B46C1"),
        ("Fee Status (Paid / Partial / Due)", 6.18, "#2C7A7B"),
        ("Current Semester (1–8)", 1.84, "#718096")
    ]
    y = 115
    bar_x0 = 430
    max_w = 770
    for lbl, val, col in items:
        d.text((70, y + 14), lbl, font=fnt(FONT_SANS_BD, 19), fill="#1A202C")
        d.rounded_rectangle([bar_x0, y + 6, bar_x0 + max_w, y + 52], radius=8, fill="#EDF2F7")
        bw = max(24, int(max_w * (val / 50.0)))
        d.rounded_rectangle([bar_x0, y + 6, bar_x0 + bw, y + 52], radius=8, fill=col)
        d.text((bar_x0 + bw + 14, y + 14), f"{val:.2f}%", font=fnt(FONT_SANS_BD, 19), fill="#1A202C")
        y += 80

    p = os.path.join(OUT_DIR, "gf_fig_2_1_gini_weights.png")
    im.save(p, quality=95)
    return p

def build_fig_4_8_benchmark():
    W, H = 1440, 680
    im = Image.new("RGB", (W, H), "#FFFFFF")
    d = ImageDraw.Draw(im)
    d.text((290, 22), "Held-Out Classification Performance: Random Forest vs. Logistic Regression", font=fnt(FONT_SANS_BD, 23), fill="#1A202C")
    d.line([(60, 68), (1380, 68)], fill="#CBD5E0", width=2)

    # Legend
    d.rectangle([500, 88, 530, 112], fill="#2B6CB0")
    d.text((542, 88), "Random Forest (120 Trees)", font=fnt(FONT_SANS_BD, 18), fill="#1A202C")
    d.rectangle([850, 88, 880, 112], fill="#A0AEC0")
    d.text((892, 88), "Logistic Regression Baseline", font=fnt(FONT_SANS_BD, 18), fill="#1A202C")

    metrics = [
        ("Accuracy", 89.87, 88.53),
        ("Precision", 87.50, 84.49),
        ("Recall", 87.50, 87.83),
        ("F1-Score", 87.50, 86.13),
        ("ROC-AUC", 96.77, 96.45)
    ]
    base_y = 570
    top_y = 165
    chart_h = base_y - top_y
    d.line([(120, base_y), (1340, base_y)], fill="#2D3748", width=3)
    d.line([(120, top_y), (120, base_y)], fill="#2D3748", width=3)

    for pct in [60, 70, 80, 90, 100]:
        yy = int(base_y - ((pct - 50) / 50.0) * chart_h)
        d.line([(115, yy), (1340, yy)], fill="#E2E8F0", width=1)
        d.text((58, yy - 10), f"{pct}%", font=fnt(FONT_SANS, 16), fill="#4A5568")

    gx = 185
    for name, rf_v, lr_v in metrics:
        h_rf = int(((rf_v - 50) / 50.0) * chart_h)
        h_lr = int(((lr_v - 50) / 50.0) * chart_h)
        d.rounded_rectangle([gx, base_y - h_rf, gx + 75, base_y], radius=6, fill="#2B6CB0")
        d.text((gx + 6, base_y - h_rf - 26), f"{rf_v:.2f}%", font=fnt(FONT_SANS_BD, 15), fill="#2B6CB0")
        d.rounded_rectangle([gx + 85, base_y - h_lr, gx + 160, base_y], radius=6, fill="#A0AEC0")
        d.text((gx + 90, base_y - h_lr - 26), f"{lr_v:.2f}%", font=fnt(FONT_SANS_BD, 15), fill="#4A5568")
        d.text((gx + 34, base_y + 18), name, font=fnt(FONT_SANS_BD, 18), fill="#1A202C")
        gx += 230

    p = os.path.join(OUT_DIR, "gf_fig_4_8_benchmark.png")
    im.save(p, quality=95)
    return p

if __name__ == "__main__":
    for fn in [build_fig_1_1, build_fig_2_1_gini, build_fig_3_1_training, build_fig_3_2_inference, build_fig_3_3_reason_decomp, build_fig_4_8_benchmark]:
        print("Created:", fn())
