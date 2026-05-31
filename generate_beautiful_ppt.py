"""
INTE 41312 – Image Processing and Computer Graphics
Practical 3 (2026): Final Presentation Generator
White Professional Theme — Bullet Points and Flowcharts
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
import os

# ── Colour Palette (White Professional Theme) ────────────────────
WHITE        = RGBColor(0xFF, 0xFF, 0xFF)
OFF_WHITE    = RGBColor(0xF4, 0xF6, 0xF9)
DARK_NAVY    = RGBColor(0x1A, 0x2E, 0x4A)
MID_BLUE     = RGBColor(0x2C, 0x5F, 0x9E)
LIGHT_BLUE   = RGBColor(0xD6, 0xE4, 0xF7)
ACCENT_TEAL  = RGBColor(0x00, 0x96, 0x88)
ACCENT_RED   = RGBColor(0xC0, 0x39, 0x2B)
ACCENT_GREEN = RGBColor(0x1E, 0x8B, 0x4C)
ACCENT_GOLD  = RGBColor(0xD4, 0x8C, 0x0A)
LIGHT_GRAY   = RGBColor(0x6C, 0x75, 0x7D)
BORDER_GRAY  = RGBColor(0xD5, 0xD8, 0xDC)
TEXT_DARK    = RGBColor(0x1C, 0x2B, 0x3A)
TEXT_MED     = RGBColor(0x3D, 0x4F, 0x63)

W = Inches(13.33)
H = Inches(7.5)

prs = Presentation()
prs.slide_width  = W
prs.slide_height = H
BLANK = prs.slide_layouts[6]

# ── Helpers ──────────────────────────────────────────────────────

def bg(slide, color=WHITE):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color

def rect(slide, l, t, w, h, fill_color=None, line_color=None, line_pt=0):
    sh = slide.shapes.add_shape(1, l, t, w, h)
    if fill_color:
        sh.fill.solid(); sh.fill.fore_color.rgb = fill_color
    else:
        sh.fill.background()
    if line_color and line_pt:
        sh.line.color.rgb = line_color; sh.line.width = Pt(line_pt)
    else:
        sh.line.fill.background()
    return sh

def txt(slide, l, t, w, h, text, size=12, bold=False, color=TEXT_DARK,
        align=PP_ALIGN.LEFT, italic=False):
    tb = slide.shapes.add_textbox(l, t, w, h)
    tf = tb.text_frame; tf.word_wrap = True
    p = tf.paragraphs[0]; p.text = text; p.alignment = align
    r = p.runs[0] if p.runs else p.add_run()
    r.font.size = Pt(size); r.font.bold = bold
    r.font.color.rgb = color; r.font.italic = italic
    return tb

def mtxt(slide, l, t, w, h, lines, size=12, color=TEXT_DARK,
         bold=False, align=PP_ALIGN.LEFT, spacing=None):
    tb = slide.shapes.add_textbox(l, t, w, h)
    tf = tb.text_frame; tf.word_wrap = True
    for i, line in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = line; p.alignment = align
        r = p.runs[0] if p.runs else p.add_run()
        r.font.size = Pt(size); r.font.bold = bold
        r.font.color.rgb = color
    return tb

def img(slide, path, l, t, w, h=None):
    if os.path.exists(path):
        if h: return slide.shapes.add_picture(path, l, t, w, h)
        else: return slide.shapes.add_picture(path, l, t, w)

def hline(slide, t, color=BORDER_GRAY, thickness=0.5):
    ln = slide.shapes.add_shape(1, Inches(0.4), t, W - Inches(0.8), Pt(thickness))
    ln.fill.solid(); ln.fill.fore_color.rgb = color
    ln.line.fill.background()

def info_card(slide, l, t, w, h, title, body_lines, title_color=MID_BLUE, icon=""):
    rect(slide, l, t, w, h, fill_color=OFF_WHITE, line_color=BORDER_GRAY, line_pt=0.8)
    rect(slide, l, t, Inches(0.06), h, fill_color=title_color)
    txt(slide, l + Inches(0.12), t + Inches(0.08), w - Inches(0.18),
        Inches(0.28), f"{icon} {title}".strip(), size=11, bold=True, color=title_color)
    hline(slide, t + Inches(0.38), color=BORDER_GRAY, thickness=0.5)
    mtxt(slide, l + Inches(0.12), t + Inches(0.45), w - Inches(0.2),
         h - Inches(0.5), body_lines, size=10.5, color=TEXT_MED)

def slide_header(slide, title, subtitle=None):
    bg(slide, WHITE)
    rect(slide, 0, 0, W, Inches(0.82), fill_color=DARK_NAVY)
    txt(slide, Inches(0.4), Inches(0.12), Inches(12.5), Inches(0.56),
        title, size=20, bold=True, color=WHITE)
    if subtitle:
        txt(slide, Inches(0.4), Inches(0.58), Inches(12.5), Inches(0.26),
            subtitle, size=11, color=LIGHT_BLUE)
    rect(slide, 0, H - Inches(0.28), W, Inches(0.28), fill_color=OFF_WHITE)
    txt(slide, Inches(0.4), H - Inches(0.26), Inches(8), Inches(0.24),
        "INTE 41312 – Image Processing and Computer Graphics  |  Practical 3 (2026)",
        size=8.5, color=LIGHT_GRAY)
    txt(slide, Inches(10), H - Inches(0.26), Inches(3), Inches(0.24),
        "Automated Blood Smear Cell Counting", size=8.5, color=LIGHT_GRAY,
        align=PP_ALIGN.RIGHT)

def img_frame(slide, path, l, t, w, h, title, step_num, step_color=MID_BLUE, caption=""):
    rect(slide, l, t, w, h + Inches(0.64),
         fill_color=WHITE, line_color=BORDER_GRAY, line_pt=0.8)
    rect(slide, l, t, w, Inches(0.32), fill_color=step_color)
    txt(slide, l + Inches(0.1), t + Inches(0.04), w - Inches(0.2), Inches(0.26),
        f"  {step_num}  |  {title}", size=9.5, bold=True, color=WHITE)
    rect(slide, l + Inches(0.06), t + Inches(0.36),
         w - Inches(0.12), h - Inches(0.06),
         fill_color=RGBColor(0xEC, 0xF0, 0xF4), line_color=BORDER_GRAY, line_pt=0.5)
    if os.path.exists(path):
        slide.shapes.add_picture(path,
            l + Inches(0.08), t + Inches(0.38),
            w - Inches(0.16), h - Inches(0.1))
    if caption:
        txt(slide, l + Inches(0.08), t + h + Inches(0.38), w - Inches(0.16),
            Inches(0.26), caption, size=8.5, color=LIGHT_GRAY, italic=True)


# ════════════════════════════════════════════════════════════════════
# SLIDE 1 — TITLE
# ════════════════════════════════════════════════════════════════════
s = prs.slides.add_slide(BLANK)
bg(s, WHITE)

# Top navy band
rect(s, 0, 0, W, Inches(0.55), fill_color=DARK_NAVY)
txt(s, Inches(0.4), Inches(0.11), Inches(12), Inches(0.35),
    "INTE 41312 – Image Processing and Computer Graphics  |  Practical 3 (2026)",
    size=11, color=LIGHT_BLUE)

# Blue accent block left
rect(s, 0, Inches(0.55), Inches(0.18), Inches(5.4), fill_color=MID_BLUE)

# Main title
txt(s, Inches(0.38), Inches(0.78), Inches(7.0), Inches(1.4),
    "Automated Blood Smear\nCell Counting",
    size=46, bold=True, color=DARK_NAVY)

# Subtitle
txt(s, Inches(0.38), Inches(2.28), Inches(6.8), Inches(0.5),
    "A Classical Image Processing Pipeline for Microscopic Medical Diagnostics",
    size=17, color=MID_BLUE, italic=True)

hline(s, Inches(2.9), color=MID_BLUE, thickness=1.5)

# Info row (2x2 grid on the left)
txt(s, Inches(0.38), Inches(3.08), Inches(3.0), Inches(0.32),
    "Course", size=10, color=LIGHT_GRAY, bold=True)
txt(s, Inches(0.38), Inches(3.38), Inches(3.0), Inches(0.32),
    "INTE 41312", size=13, color=TEXT_DARK, bold=True)

txt(s, Inches(3.5), Inches(3.08), Inches(3.5), Inches(0.32),
    "Practical", size=10, color=LIGHT_GRAY, bold=True)
txt(s, Inches(3.5), Inches(3.38), Inches(3.5), Inches(0.32),
    "Practical 3  –  2026", size=13, color=TEXT_DARK, bold=True)

txt(s, Inches(0.38), Inches(3.82), Inches(3.0), Inches(0.32),
    "Student", size=10, color=LIGHT_GRAY, bold=True)
txt(s, Inches(0.38), Inches(4.12), Inches(3.0), Inches(0.32),
    "[Your Name]\n[Index Number]", size=13, color=TEXT_DARK, bold=True)

txt(s, Inches(3.5), Inches(3.82), Inches(3.5), Inches(0.32),
    "Supervisor", size=10, color=LIGHT_GRAY, bold=True)
txt(s, Inches(3.5), Inches(4.12), Inches(3.5), Inches(0.32),
    "Ms. Umaya Balagalla", size=13, color=TEXT_DARK, bold=True)

# Add large blood smear image on the right
img_frame(s, "step5b_final_output.jpg",
          Inches(7.3), Inches(0.8), Inches(5.6), Inches(4.0),
          "Automated Watershed Result", "OUTPUT", ACCENT_GREEN)

# Pipeline preview strip
rect(s, Inches(0.38), Inches(5.05), Inches(12.56), Inches(1.6),
     fill_color=OFF_WHITE, line_color=BORDER_GRAY, line_pt=0.8)
txt(s, Inches(0.55), Inches(5.12), Inches(5), Inches(0.3),
    "Pipeline Overview", size=10, bold=True, color=LIGHT_GRAY)

steps = [("1","Grayscale",ACCENT_TEAL),("2","CLAHE",MID_BLUE),
         ("3","Median Filter",MID_BLUE),("4","Otsu Threshold",ACCENT_GOLD),
         ("5","Morphology",ACCENT_GOLD),("6","Distance Transform",ACCENT_RED),
         ("7","Watershed",ACCENT_RED),("8","Count & Label",ACCENT_GREEN)]
sw = Inches(1.5); sg = Inches(0.08); sx = Inches(0.42)
for i,(n,lbl,col) in enumerate(steps):
    bx = sx + i*(sw+sg)
    rect(s, bx, Inches(5.5), sw, Inches(0.9), fill_color=col)
    txt(s, bx, Inches(5.55), sw, Inches(0.32),
        n, size=16, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
    txt(s, bx, Inches(5.88), sw, Inches(0.5),
        lbl, size=8.5, color=WHITE, align=PP_ALIGN.CENTER)
    if i < len(steps)-1:
        txt(s, bx+sw+Inches(0.01), Inches(5.82), Inches(0.08), Inches(0.3),
            "›", size=13, color=LIGHT_GRAY, align=PP_ALIGN.CENTER)

# Dataset credit
rect(s, Inches(0.38), Inches(6.72), Inches(12.56), Inches(0.36),
     fill_color=LIGHT_BLUE, line_color=BORDER_GRAY, line_pt=0.5)
txt(s, Inches(0.55), Inches(6.76), Inches(12), Inches(0.28),
    "Dataset: BCCD Dataset  –  BloodImage_00275  |  Hospital Clinic of Barcelona  |  CellaVision DM96 Analyzer",
    size=9, color=MID_BLUE)


# ════════════════════════════════════════════════════════════════════
# SLIDE 2 — PROBLEM & MOTIVATION (Simplified to Bullet Points)
# ════════════════════════════════════════════════════════════════════
s = prs.slides.add_slide(BLANK)
slide_header(s, "Problem Statement & Medical Motivation",
             "Why automate blood smear cell counting?")

# Left: problem
info_card(s, Inches(0.4), Inches(1.02), Inches(5.9), Inches(2.6),
    "Challenges of Manual Counting", [
    "• Time-consuming (5–15 minutes per slide)",
    "• Observer fatigue in high-volume labs",
    "• Inter-observer variability (inconsistent results)",
    "• Not scalable to modern diagnostic demands",
], title_color=ACCENT_RED)

info_card(s, Inches(0.4), Inches(3.78), Inches(5.9), Inches(2.6),
    "The Proposed Solution", [
    "• Input: Raw microscopic blood smear image",
    "• Processing: Automated segmentation pipeline",
    "• Output: Objective, instant cell region count",
    "• Benefit: Eliminates observer dependency and fatigue",
], title_color=ACCENT_GREEN)

# Right: applications
info_card(s, Inches(6.7), Inches(1.02), Inches(6.23), Inches(1.32),
    "Malaria Detection", [
    "• Identifies RBCs infected by Plasmodium parasites",
    "• Automates a labour-intensive gold standard process",
], title_color=ACCENT_RED, icon="")

info_card(s, Inches(6.7), Inches(2.5), Inches(6.23), Inches(1.32),
    "Leukaemia Screening", [
    "• Highlights abnormal WBC counts and morphology",
    "• Enables faster clinical intervention",
], title_color=MID_BLUE, icon="")

info_card(s, Inches(6.7), Inches(3.98), Inches(6.23), Inches(1.32),
    "Complete Blood Count (CBC)", [
    "• Crucial for RBC, WBC and platelet assessment",
    "• Reduces lab turnaround time significantly",
], title_color=ACCENT_TEAL, icon="")

info_card(s, Inches(6.7), Inches(5.46), Inches(6.23), Inches(0.9),
    "Academic Note", [
    "• Segments pixel regions, does NOT classify biological cell types.",
], title_color=ACCENT_GOLD, icon="")


# ════════════════════════════════════════════════════════════════════
# SLIDE 3 — FULL PIPELINE DIAGRAM
# ════════════════════════════════════════════════════════════════════
s = prs.slides.add_slide(BLANK)
slide_header(s, "Complete Image Processing Pipeline",
             "8-step curriculum-aligned pipeline — Lectures 4, 6, 8, 9")

cols = [
    ("01", "Image\nAcquisition", "• Load image\n• BCCD dataset",
     "Lecture 1", ACCENT_TEAL),
    ("02", "Grayscale\nConversion", "• RGB to intensity\n• 1 channel",
     "Lecture 9", MID_BLUE),
    ("03", "CLAHE\nEqualisation", "• Fixes uneven\n  illumination",
     "Lecture 4", MID_BLUE),
    ("04", "Median\nFiltering", "• 5×5 non-linear\n• Removes noise",
     "Lecture 6", MID_BLUE),
    ("05", "Otsu\nThresholding", "• Auto binarisation\n• Hole filling",
     "Lecture 4", ACCENT_GOLD),
    ("06", "Morphology\n& Borders", "• 7×7 ellipse kernel\n• Border clearing",
     "Lecture 9", ACCENT_GOLD),
    ("07", "Distance\nTransform", "• Finds cell centres\n• Watershed markers",
     "Lecture 8", ACCENT_RED),
    ("08", "Watershed\n& Count", "• Separates cells\n• Filters debris",
     "Lecture 8", ACCENT_GREEN),
]

cw = Inches(1.55); ch = Inches(3.85); gap = Inches(0.1); cx0 = Inches(0.28)
cy = Inches(0.98)

for i,(num,title,desc,lec,col) in enumerate(cols):
    bx = cx0 + i*(cw+gap)
    rect(s, bx, cy, cw, ch, fill_color=WHITE, line_color=BORDER_GRAY, line_pt=0.8)
    rect(s, bx, cy, cw, Inches(0.36), fill_color=col)
    txt(s, bx, cy+Inches(0.04), cw, Inches(0.3),
        num, size=14, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
    txt(s, bx+Inches(0.06), cy+Inches(0.44), cw-Inches(0.12), Inches(0.7),
        title, size=12, bold=True, color=col, align=PP_ALIGN.CENTER)
    txt(s, bx+Inches(0.07), cy+Inches(1.18), cw-Inches(0.14), Inches(1.5),
        desc, size=9.5, color=TEXT_MED, align=PP_ALIGN.CENTER)
    rect(s, bx+Inches(0.06), cy+Inches(2.78), cw-Inches(0.12), Inches(0.36),
         fill_color=LIGHT_BLUE, line_color=BORDER_GRAY, line_pt=0.5)
    txt(s, bx+Inches(0.07), cy+Inches(2.82), cw-Inches(0.14), Inches(0.3),
        lec, size=8.5, color=MID_BLUE, bold=True, align=PP_ALIGN.CENTER)
    if i < len(cols)-1:
        # Drawing an arrow instead of just '›' for a better flowchart feel
        txt(s, bx+cw+Inches(0.01), cy+Inches(1.6), Inches(0.1), Inches(0.3),
            "→", size=20, color=LIGHT_GRAY, align=PP_ALIGN.CENTER)

# Accuracy improvements row
rect(s, Inches(0.28), Inches(5.0), Inches(12.78), Inches(0.58),
     fill_color=RGBColor(0xE8,0xF5,0xE9), line_color=ACCENT_GREEN, line_pt=1)
txt(s, Inches(0.45), Inches(5.06), Inches(12.4), Inches(0.46),
    "Accuracy Improvements Applied (OpenCV Only):   "
    "Fix 1: CLAHE Illumination Equalisation  |  "
    "Fix 2: Border Clearing  |  "
    "Fix 3: Area + Circularity Debris Filtering",
    size=10.5, color=ACCENT_GREEN, bold=True)

# Important note
rect(s, Inches(0.28), Inches(5.72), Inches(12.78), Inches(0.56),
     fill_color=RGBColor(0xFF,0xF8,0xE1), line_color=ACCENT_GOLD, line_pt=1)
txt(s, Inches(0.45), Inches(5.78), Inches(12.4), Inches(0.46),
    "Academic Note: This pipeline performs image segmentation approximation — not biological cell classification. "
    "Results represent pixel regions corresponding to cell-like structures under microscope imaging conditions.",
    size=10, color=ACCENT_GOLD)


# ════════════════════════════════════════════════════════════════════
# SLIDE 4 — STEP 1 & 2  (Simplified Bullet Points)
# ════════════════════════════════════════════════════════════════════
s = prs.slides.add_slide(BLANK)
slide_header(s, "Steps 1–3: Image Acquisition, Grayscale Conversion & CLAHE",
             "Lecture 1 / Lecture 9 / Lecture 4")

IW = Inches(4.0); IH = Inches(3.0)

img_frame(s, "step0_original.jpg",
          Inches(0.3), Inches(0.98), IW, IH,
          "Original Blood Smear Image", "STEP 01", ACCENT_TEAL,
          "Real BCCD dataset image — BloodImage_00275")

img_frame(s, "step1_grayscale.jpg",
          Inches(4.6), Inches(0.98), IW, IH,
          "Grayscale Conversion", "STEP 02", MID_BLUE,
          "cv2.cvtColor(img, cv2.COLOR_BGR2GRAY) — Lecture 9")

img_frame(s, "step1b_clahe.jpg",
          Inches(8.9), Inches(0.98), IW, IH,
          "CLAHE Equalisation", "FIX 01", ACCENT_TEAL,
          "cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8,8)) — Lecture 4")

# Detail cards below
info_card(s, Inches(0.3), Inches(4.38), Inches(4.0), Inches(2.7),
    "Why Grayscale?", [
    "• Relies on pixel intensity differences",
    "• Dark cells vs bright plasma background",
    "• Reduces computational load",
    "• Preserves required spatial information",
], title_color=MID_BLUE)

info_card(s, Inches(4.6), Inches(4.38), Inches(4.0), Inches(2.7),
    "Why CLAHE?", [
    "• Otsu assumes uniform illumination",
    "• Microscope images often have uneven lighting",
    "• CLAHE equalises 8x8 tiles independently",
    "• Provides a uniform input for thresholding",
], title_color=ACCENT_TEAL)

info_card(s, Inches(8.9), Inches(4.38), Inches(4.0), Inches(2.7),
    "What is Visible in the Image?", [
    "• Red Blood Cells (RBCs): Pink/reddish circular discs",
    "• White Blood Cell (WBC): 1 large purple cell",
    "• Background Plasma: Bright yellow-white medium",
    "• Platelets & Artifacts: Tiny dots / debris",
], title_color=ACCENT_GOLD)


# ════════════════════════════════════════════════════════════════════
# SLIDE 5 — STEP 3 & 4
# ════════════════════════════════════════════════════════════════════
s = prs.slides.add_slide(BLANK)
slide_header(s, "Steps 3–4: Median Filtering & Otsu Thresholding",
             "Lecture 6 / Lecture 4")

img_frame(s, "step2_filtered.jpg",
          Inches(0.3), Inches(0.98), Inches(6.1), Inches(3.6),
          "After Median Filtering", "STEP 03 — Lecture 6", MID_BLUE,
          "cv2.medianBlur(gray, 5) — 5x5 non-linear spatial filter")

img_frame(s, "step3_threshold.jpg",
          Inches(6.9), Inches(0.98), Inches(6.1), Inches(3.6),
          "After Otsu Thresholding + Hole Filling", "STEP 04 — Lecture 4", ACCENT_GOLD,
          "THRESH_BINARY_INV + THRESH_OTSU | cv2.drawContours hole fill")

info_card(s, Inches(0.3), Inches(4.88), Inches(6.1), Inches(2.1),
    "Median Filter — Why Not Gaussian?", [
    "• NON-LINEAR: Replaces pixel with median of 5x5 area",
    "• Removes salt-and-pepper noise effectively",
    "• STRICTLY PRESERVES sharp cell boundary edges",
    "• (Gaussian blur would smear boundaries)",
], title_color=MID_BLUE)

info_card(s, Inches(6.9), Inches(4.88), Inches(6.1), Inches(2.1),
    "Otsu + Hole Filling — Biological Challenge", [
    "• Otsu automatically finds optimal threshold",
    "• THRESH_BINARY_INV makes dark cells white, bright plasma black",
    "• Biological issue: RBCs are biconcave (lighter centres)",
    "• Fix: Hole filling reduces intensity-based fragmentation",
], title_color=ACCENT_GOLD)


# ════════════════════════════════════════════════════════════════════
# SLIDE 6 — STEP 5 & FIX2
# ════════════════════════════════════════════════════════════════════
s = prs.slides.add_slide(BLANK)
slide_header(s, "Step 5: Morphological Opening & Border Clearing",
             "Lecture 9")

img_frame(s, "step4_morphology_bg.jpg",
          Inches(0.3), Inches(0.98), Inches(6.1), Inches(3.6),
          "After Morphological Opening + Sure Background", "STEP 05 — Lecture 9",
          ACCENT_GOLD, "cv2.morphologyEx(MORPH_OPEN) | 7x7 elliptical kernel")

img_frame(s, "step4b_border_cleared.jpg",
          Inches(6.9), Inches(0.98), Inches(6.1), Inches(3.6),
          "After Border Clearing", "FIX 02 — Accuracy Improvement",
          ACCENT_TEAL, "cv2.bitwise_and with 12-pixel inset border mask")

info_card(s, Inches(0.3), Inches(4.88), Inches(6.1), Inches(2.1),
    "Morphological Opening (Erosion + Dilation)", [
    "• EROSION: Shrinks regions, destroying small noise components",
    "• DILATION: Restores remaining large cells to original size",
    "• 7x7 ELLIPTICAL kernel avoids harsh corner artifacts",
    "• Result: Isolated noise removed, cell shapes preserved",
], title_color=ACCENT_GOLD)

info_card(s, Inches(6.9), Inches(4.88), Inches(6.1), Inches(2.1),
    "Border Clearing — Accuracy Fix", [
    "• Problem: Boundary cells are partial and cannot be validated",
    "• Inflates count and skews statistical analysis",
    "• Fix: Applied a 12-pixel inset rectangular mask (bitwise_AND)",
    "• Standard practice in biomedical image computing",
], title_color=ACCENT_TEAL)


# ════════════════════════════════════════════════════════════════════
# SLIDE 7 — STEP 6
# ════════════════════════════════════════════════════════════════════
s = prs.slides.add_slide(BLANK)
slide_header(s, "Step 6: Distance Transform & Sure Foreground Extraction",
             "Lecture 8")

img_frame(s, "step5a_distance_transform.jpg",
          Inches(0.3), Inches(0.98), Inches(6.1), Inches(3.6),
          "Distance Transform Heatmap", "STEP 06a — Lecture 8", ACCENT_RED,
          "cv2.distanceTransform(DIST_L2) — brighter = further from background")

img_frame(s, "step5b_sure_foreground.jpg",
          Inches(6.9), Inches(0.98), Inches(6.1), Inches(3.6),
          "Sure Foreground Peaks (threshold = 0.2 x max)", "STEP 06b — Lecture 8",
          ACCENT_RED, "Only the bright centre peaks remain — these become watershed markers")

info_card(s, Inches(0.3), Inches(4.88), Inches(6.1), Inches(2.1),
    "Distance Transform — How It Works", [
    "• Computes distance of each white pixel to nearest black pixel",
    "• Creates a 'heat map' where the brightest pixels are at centres",
    "• Works even when cells are overlapping and touching",
    "• Allows locating individual centres inside merged blobs",
], title_color=ACCENT_RED)

info_card(s, Inches(6.9), Inches(4.88), Inches(6.1), Inches(2.1),
    "Sure Foreground — Threshold at 0.2", [
    "• Pixels > 0.2 x maximum distance = 'sure foreground'",
    "• Acts as guaranteed seed markers for watershed",
    "• 0.2 chosen empirically (balances merging vs noise peaks)",
    "• Solves core problem of separating overlapping cells",
], title_color=ACCENT_RED)


# ════════════════════════════════════════════════════════════════════
# SLIDE 8 — STEP 7
# ════════════════════════════════════════════════════════════════════
s = prs.slides.add_slide(BLANK)
slide_header(s, "Step 7: Watershed Segmentation & Final Cell Count",
             "Lecture 8 — Core segmentation algorithm")

img_frame(s, "step0_original.jpg",
          Inches(0.3), Inches(0.98), Inches(5.8), Inches(3.55),
          "Input — Original Image (Reference)", "BEFORE", LIGHT_GRAY,
          "Many cells touching and overlapping — impossible to count by thresholding alone")

img_frame(s, "step5b_final_output.jpg",
          Inches(6.6), Inches(0.98), Inches(6.43), Inches(3.55),
          "FINAL OUTPUT — Watershed Segmented", "STEP 07",
          ACCENT_GREEN,
          "Green lines = watershed boundaries | Numbers = valid cell labels")

info_card(s, Inches(0.3), Inches(4.7), Inches(5.8), Inches(2.38),
    "Watershed Algorithm (Common Viva Question)", [
    "• Uses sure-foreground peaks as flood-fill seeds (markers)",
    "• Floods outward from each marker in the distance map",
    "• When two flood regions meet, a boundary is drawn",
    "• Advantage: Successfully separates overlapping cells that",
    "  basic thresholding merges into a single blob.",
], title_color=ACCENT_GREEN)

info_card(s, Inches(6.6), Inches(4.7), Inches(6.43), Inches(2.38),
    "Area + Circularity Filtering (Fix 3)", [
    "• AREA FILTER:  800 < area < 12,000 pixels",
    "  (Removes small platelets/dust and massive overlapping clusters)",
    "• CIRCULARITY FILTER:  4*pi*Area / Perimeter² > 0.25",
    "  (Rejects irregular debris; real cells are ~0.4 to 0.85)",
    "• Result: 22 raw regions → 14 valid cells after filtering",
], title_color=ACCENT_TEAL)


# ════════════════════════════════════════════════════════════════════
# NEW SLIDE 9 — TECHNOLOGIES USED
# ════════════════════════════════════════════════════════════════════
s = prs.slides.add_slide(BLANK)
slide_header(s, "Technologies Used", "Core stack for the automated pipeline")

info_card(s, Inches(1.5), Inches(1.5), Inches(10.33), Inches(1.5),
    "Python", [
    "• High-level programming language used for the main script.",
    "• Ensures readability and rapid prototyping.",
], title_color=MID_BLUE)

info_card(s, Inches(1.5), Inches(3.2), Inches(10.33), Inches(1.5),
    "OpenCV (cv2)", [
    "• Core computer vision library utilized for all classical image processing tasks.",
    "• Implements thresholding, morphology, distance transform, and watershed.",
], title_color=ACCENT_GREEN)

info_card(s, Inches(1.5), Inches(4.9), Inches(10.33), Inches(1.5),
    "NumPy", [
    "• Underlying mathematical framework for image matrix operations.",
    "• Handles arrays, data types, and filtering logic seamlessly.",
], title_color=ACCENT_GOLD)


# ════════════════════════════════════════════════════════════════════
# NEW SLIDE 10 — ACCURACY IMPROVEMENTS (Before vs After)
# ════════════════════════════════════════════════════════════════════
s = prs.slides.add_slide(BLANK)
slide_header(s, "Accuracy Improvements: Before vs After",
             "Demonstrating pipeline refinements and their impact")

# A 2x2 grid approach using rect and txt
rect(s, Inches(1.5), Inches(1.5), Inches(5.0), Inches(0.6), fill_color=ACCENT_RED)
txt(s, Inches(1.5), Inches(1.6), Inches(5.0), Inches(0.4), "Before (Common Issues)", size=16, bold=True, color=WHITE, align=PP_ALIGN.CENTER)

rect(s, Inches(6.83), Inches(1.5), Inches(5.0), Inches(0.6), fill_color=ACCENT_GREEN)
txt(s, Inches(6.83), Inches(1.6), Inches(5.0), Inches(0.4), "After (Pipeline Fixes)", size=16, bold=True, color=WHITE, align=PP_ALIGN.CENTER)

rows = [
    ("Uneven microscope illumination", "CLAHE equalisation applied"),
    ("Partial border cells counted", "Border clearing mask implemented"),
    ("Irregular debris and noise counted", "Area + Circularity filtering introduced"),
    ("Raw Count = 22 regions", "Final Count = 14 valid cells"),
]

for i, (before, after) in enumerate(rows):
    y = Inches(2.3) + i * Inches(1.0)
    
    # Before box
    rect(s, Inches(1.5), y, Inches(5.0), Inches(0.8), fill_color=OFF_WHITE, line_color=BORDER_GRAY, line_pt=1)
    txt(s, Inches(1.6), y + Inches(0.25), Inches(4.8), Inches(0.3), before, size=12, color=TEXT_DARK, align=PP_ALIGN.CENTER)
    
    # Arrow
    txt(s, Inches(6.55), y + Inches(0.25), Inches(0.2), Inches(0.3), "→", size=16, color=LIGHT_GRAY, align=PP_ALIGN.CENTER)
    
    # After box
    rect(s, Inches(6.83), y, Inches(5.0), Inches(0.8), fill_color=RGBColor(0xE8,0xF5,0xE9), line_color=ACCENT_GREEN, line_pt=1)
    txt(s, Inches(6.93), y + Inches(0.25), Inches(4.8), Inches(0.3), after, size=12, bold=True, color=ACCENT_GREEN, align=PP_ALIGN.CENTER)


# ════════════════════════════════════════════════════════════════════
# SLIDE 11 — CODE OVERVIEW
# ════════════════════════════════════════════════════════════════════
s = prs.slides.add_slide(BLANK)
slide_header(s, "Python / OpenCV Implementation",
             "Complete code walkthrough — all steps shown")

rect(s, Inches(0.3), Inches(0.92), Inches(12.73), Inches(5.85),
     fill_color=RGBColor(0xF7,0xF9,0xFC), line_color=BORDER_GRAY, line_pt=0.8)

code = [
    ("import cv2, numpy as np", LIGHT_GRAY),
    ("", WHITE),
    ("# STEP 2: Grayscale  (Lecture 9)", ACCENT_TEAL),
    ("gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)", TEXT_DARK),
    ("", WHITE),
    ("# FIX 1: CLAHE Illumination Equalisation  (Lecture 4)", ACCENT_TEAL),
    ("clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8,8))", TEXT_DARK),
    ("gray  = clahe.apply(gray)", TEXT_DARK),
    ("", WHITE),
    ("# STEP 3: Median Filter  (Lecture 6)", ACCENT_TEAL),
    ("filtered = cv2.medianBlur(gray, 5)", TEXT_DARK),
    ("", WHITE),
    ("# STEP 4: Otsu Thresholding + Hole Fill  (Lecture 4)", ACCENT_TEAL),
    ("_, thresh = cv2.threshold(filtered, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)", TEXT_DARK),
    ("contours, _ = cv2.findContours(thresh, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_SIMPLE)", TEXT_DARK),
    ("for i in range(len(contours)): cv2.drawContours(thresh, contours, i, 255, -1)", ACCENT_GOLD),
    ("", WHITE),
    ("# STEP 5: Morphological Opening + Border Clear  (Lecture 9)", ACCENT_TEAL),
    ("kernel  = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))", TEXT_DARK),
    ("opening = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, kernel)", TEXT_DARK),
    ("", WHITE),
    ("# STEP 6: Distance Transform  (Lecture 8)", ACCENT_TEAL),
    ("dist    = cv2.distanceTransform(opening, cv2.DIST_L2, 5)", TEXT_DARK),
    ("_, sure_fg = cv2.threshold(dist, 0.2 * dist.max(), 255, 0)  # 0.2 empirically chosen", TEXT_DARK),
    ("", WHITE),
    ("# STEP 7: Watershed + Area/Circularity Filtering  (Lecture 8)", ACCENT_TEAL),
    ("_, markers = cv2.connectedComponents(np.uint8(sure_fg))", TEXT_DARK),
    ("cv2.watershed(img_copy, markers + 1)", TEXT_DARK),
    ("total = len([l for l in valid_labels])  # after area + circularity filter", ACCENT_GREEN),
]

tb = s.shapes.add_textbox(Inches(0.5), Inches(1.0), Inches(12.3), Inches(5.7))
tf = tb.text_frame; tf.word_wrap = False
for i,(line,col) in enumerate(code):
    p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
    p.text = line
    r = p.runs[0] if p.runs else p.add_run()
    r.font.size = Pt(10.5); r.font.name = "Courier New"; r.font.color.rgb = col


# ════════════════════════════════════════════════════════════════════
# SLIDE 12 — EVALUATION & LIMITATIONS
# ════════════════════════════════════════════════════════════════════
s = prs.slides.add_slide(BLANK)
slide_header(s, "Evaluation, Limitations & Conclusion",
             "Academic assessment of the pipeline performance")

info_card(s, Inches(0.3), Inches(1.02), Inches(6.1), Inches(2.55),
    "Pipeline Performance Summary", [
    "• Raw watershed regions detected: 22",
    "• Valid cells after filtering: 14",
    "• False positives removed by filters: 8",
    "• All curriculum steps implemented: YES",
    "• External libraries used: NO",
], title_color=ACCENT_GREEN)

info_card(s, Inches(6.7), Inches(1.02), Inches(6.23), Inches(2.55),
    "Future Evaluation Metrics", [
    "To validate clinically, these metrics would be assessed:",
    "• Precision: Correct cell regions / Total detected",
    "• Recall: Correct cell regions / Total actual",
    "• F1-Score: Harmonic mean of Precision & Recall",
    "• Error Rate: Falsely merged or split regions",
    "• Consistency: Stability across different images",
], title_color=MID_BLUE)

info_card(s, Inches(0.3), Inches(3.72), Inches(6.1), Inches(2.85),
    "Known Limitations", [
    "• Tightly overlapping cells cannot be separated",
    "  by classical morphological operations alone",
    "• Otsu performance depends on staining quality",
    "• Morphological opening may miss clustered platelets",
    "• Pipeline does NOT identify biological cell types",
    "  — only segments pixel regions",
    "• Parameters (e.g. threshold, circularity) are empirically tuned",
], title_color=ACCENT_RED)

info_card(s, Inches(6.7), Inches(3.72), Inches(6.23), Inches(2.85),
    "Conclusion", [
    "This project implements a complete 7-step classical",
    "image processing pipeline for blood smear analysis.",
    "",
    "Successfully demonstrates key curriculum topics:",
    "  • Histogram & Thresholding (Lec 4)",
    "  • Spatial Filtering (Lec 6)",
    "  • Segmentation via Watershed (Lec 8)",
    "  • Morphological Operations (Lec 9)",
    "",
    "VIVA STATEMENT:",
    "This is a segmentation-based estimation system,",
    "not a medical diagnostic device.",
], title_color=ACCENT_GREEN)


# ── Save ─────────────────────────────────────────────────────────
out = "Practical3_White_Final_V2.pptx"
prs.save(out)
print(f"DONE — Generated: {out}")
print(f"Slides: {len(prs.slides)}")
