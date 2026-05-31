"""
INTE 41312 - Image Processing and Computer Graphics
Practical 3 (2026): Image Processing Application
Scenario: Automated Blood Smear Cell Counting for Medical Diagnostics

Pipeline (7 Steps):
  1. Image Acquisition
  2. Grayscale Conversion          (Lecture 9)
  3. CLAHE + Median Filtering      (Lecture 4 / Lecture 6)
  4. Otsu Thresholding + Hole Fill (Lecture 4)
  5. Morphological Opening         (Lecture 9)
  6. Distance Transform + Watershed (Lecture 8)
  7. Area Filtering + Counting

Accuracy Improvements Applied (Option A - OpenCV only):
  FIX 1: CLAHE illumination equalisation before thresholding
  FIX 2: Border clearing to exclude partial edge cells
  FIX 4: Area-based debris filtering after watershed
"""

import cv2
import numpy as np
import os

# ─────────────────────────────────────────────────────────────────
# SYNTHETIC FALLBACK (for testing only — not used in submission)
# ─────────────────────────────────────────────────────────────────
def create_synthetic_blood_smear(filename='sample_blood_smear.jpg'):
    """Generates a synthetic blood smear image for testing only."""
    print("WARNING: Real image not found. Generating synthetic test image...")
    img = np.ones((600, 800, 3), dtype=np.uint8) * np.array([240, 230, 250], dtype=np.uint8)
    np.random.seed(42)
    for _ in range(35):
        x = np.random.randint(50, 750)
        y = np.random.randint(50, 550)
        r = np.random.randint(25, 40)
        cv2.circle(img, (x, y), r, (160, 130, 200), -1)
        cv2.circle(img, (x, y), int(r*0.5), (200, 185, 220), -1)
        cv2.circle(img, (x, y), r, (130, 100, 170), 2)
    for _ in range(2):
        x = np.random.randint(100, 700)
        y = np.random.randint(100, 500)
        r = np.random.randint(45, 60)
        cv2.circle(img, (x, y), r, (210, 190, 230), -1)
        cv2.circle(img, (x-10, y), 15, (100, 60, 140), -1)
        cv2.circle(img, (x+10, y+10), 18, (100, 60, 140), -1)
    cv2.imwrite(filename, img)
    return filename


# ─────────────────────────────────────────────────────────────────
# MAIN PIPELINE
# ─────────────────────────────────────────────────────────────────
def process_image(filename):
    print(f"\nProcessing: {filename}")
    print("=" * 55)

    # ── STEP 0: Load original ────────────────────────────────────
    img = cv2.imread(filename)
    if img is None:
        print("ERROR: Could not read image. Check filename and path.")
        return
    h_img, w_img = img.shape[:2]
    cv2.imwrite('step0_original.jpg', img)
    print("[Step 0] Image loaded successfully.")

    # ── STEP 1: Grayscale Conversion (Lecture 9) ─────────────────
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    cv2.imwrite('step1_grayscale.jpg', gray)
    print("[Step 1] Grayscale conversion done.")

    # ── FIX 1: CLAHE Illumination Equalisation (Lecture 4) ───────
    # Corrects uneven microscope illumination so Otsu works uniformly
    # Divides image into 8x8 tiles, equalises each independently
    # Prevents brighter centre / darker corner effect in microscope images
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
    gray = clahe.apply(gray)
    cv2.imwrite('step1b_clahe.jpg', gray)
    print("[Fix 1] CLAHE illumination equalisation applied.")

    # ── STEP 2: Median Filtering (Lecture 6) ─────────────────────
    # Non-linear 5x5 filter removes salt-and-pepper noise
    # Preserves sharp cell boundary edges better than Gaussian blur
    filtered = cv2.medianBlur(gray, 5)
    cv2.imwrite('step2_filtered.jpg', filtered)
    print("[Step 2] Median filtering done.")

    # ── STEP 3: Otsu Thresholding + Hole Filling (Lecture 4) ─────
    # THRESH_BINARY_INV: dark cells -> white, bright plasma -> black
    _, thresh = cv2.threshold(
        filtered, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)

    # Fill internal 'donut holes' caused by RBC biconcave structure
    # This is a preprocessing design choice to reduce fragmentation
    contours_hole, _ = cv2.findContours(
        thresh, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_SIMPLE)
    for i in range(len(contours_hole)):
        cv2.drawContours(thresh, contours_hole, i, 255, -1)
    cv2.imwrite('step3_threshold.jpg', thresh)
    print("[Step 3] Otsu thresholding + hole filling done.")

    # ── STEP 4: Morphological Opening (Lecture 9) ─────────────────
    # 7x7 elliptical kernel (better than square for circular cells)
    # Opening = Erosion + Dilation: removes small isolated noise components
    # Dilation then computes sure-background for watershed markers
    # 7x7 elliptical kernel — optimal balance for this image density
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))
    opening = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, kernel, iterations=1)
    sure_bg = cv2.dilate(opening, kernel, iterations=2)
    cv2.imwrite('step4_morphology_bg.jpg', sure_bg)
    print("[Step 4] Morphological opening done.")

    # ── FIX 2: Border Clearing ────────────────────────────────────
    # Remove any white region within 12 pixels of image boundary
    # Partial cells at edges are incomplete objects — exclude from counting
    border_mask = np.zeros_like(opening)
    cv2.rectangle(border_mask, (12, 12), (w_img - 12, h_img - 12), 255, -1)
    opening = cv2.bitwise_and(opening, border_mask)
    sure_bg  = cv2.bitwise_and(sure_bg, border_mask)
    cv2.imwrite('step4b_border_cleared.jpg', opening)
    print("[Fix 2] Border clearing applied — partial edge cells removed.")

    # ── STEP 5: Distance Transform (Lecture 8) ────────────────────
    # Assigns each pixel its distance to the nearest background pixel
    # Bright peaks = geometric centers of cells
    dist_transform = cv2.distanceTransform(opening, cv2.DIST_L2, 5)
    dist_norm = cv2.normalize(
        dist_transform, None, 0, 255, cv2.NORM_MINMAX).astype(np.uint8)
    cv2.imwrite('step5a_distance_transform.jpg', dist_norm)
    print("[Step 5a] Distance transform computed.")

    # Sure foreground: pixels above 20% of maximum distance value
    # 0.2 chosen empirically — best balance between merging and over-splitting
    _, sure_fg = cv2.threshold(
        dist_transform, 0.2 * dist_transform.max(), 255, 0)
    sure_fg = np.uint8(sure_fg)
    cv2.imwrite('step5b_sure_foreground.jpg', sure_fg)
    print("[Step 5b] Sure foreground peaks extracted (threshold=0.2).")

    # ── STEP 6: Watershed Segmentation (Lecture 8) ────────────────
    unknown = cv2.subtract(sure_bg, sure_fg)
    _, markers = cv2.connectedComponents(sure_fg)
    markers = markers + 1
    markers[unknown == 255] = 0

    img_ws = img.copy()
    cv2.watershed(img_ws, markers)
    print("[Step 6] Watershed segmentation applied.")

    # ── FIX 4: Area-Based Debris Filtering ────────────────────────
    # RBCs ~25-40px radius -> area ~1960-5000 px²
    # WBCs larger          -> area up to ~12000 px²
    # Anything smaller = platelet/debris, anything larger = merged cluster
    MIN_CELL_AREA = 1200
    MAX_CELL_AREA = 12000
    MIN_CIRCULARITY = 0.25  # 1.0 = perfect circle; real cells ~0.4-0.85

    output = img_ws.copy()
    output[markers == -1] = [0, 200, 0]  # watershed boundaries in green

    raw_count = len([l for l in np.unique(markers) if l > 1])
    valid_labels = []

    for label in np.unique(markers):
        if label <= 1:  # skip background (1) and boundary (-1)
            continue

        area = int(np.sum(markers == label))
        if not (MIN_CELL_AREA <= area <= MAX_CELL_AREA):
            continue   # too small (debris) or too large (unresolved cluster)

        # CIRCULARITY CHECK — real blood cells are roughly circular
        # circularity = 4*pi*area / perimeter^2  (1.0 = perfect circle)
        # Irregular debris/fragments have very low circularity
        cell_mask = np.uint8(markers == label) * 255
        contours_c, _ = cv2.findContours(
            cell_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        if not contours_c:
            continue
        perimeter = cv2.arcLength(contours_c[0], True)
        if perimeter == 0:
            continue
        circularity = (4 * np.pi * area) / (perimeter ** 2)
        if circularity < MIN_CIRCULARITY:
            continue   # too irregular — likely debris or artifact

        valid_labels.append(label)

    total_cells = len(valid_labels)
    print(f"[Fix 4] Area + Circularity filtering: {raw_count} raw regions "
          f"-> {total_cells} valid cells after debris removal.")

    # ── STEP 7: Final Output — Watershed (Lecture 8) ─────────────
    # Label each valid cell with its number on the output image
    for idx, label in enumerate(valid_labels):
        cell_mask = np.uint8(markers == label) * 255
        contours, _ = cv2.findContours(
            cell_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        if contours:
            M = cv2.moments(contours[0])
            if M["m00"] != 0:
                cx = int(M["m10"] / M["m00"])
                cy = int(M["m01"] / M["m00"])
                cv2.putText(output, str(idx + 1),
                            (cx - 8, cy + 5),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.45,
                            (255, 255, 255), 1)

    # Write total count and save final image

    cv2.putText(output,
                f"Total Cells Counted: {total_cells}",
                (20, 35), cv2.FONT_HERSHEY_SIMPLEX,
                0.9, (0, 0, 220), 2)

    cv2.imwrite('step5b_final_output.jpg', output)

    print("=" * 55)
    print(f"PIPELINE COMPLETE")
    print(f"Total cell-like regions estimated: {total_cells}")
    print(f"Step images saved:")
    saved = [
        "step0_original.jpg            - Original image (Step 0)",
        "step1_grayscale.jpg           - Grayscale (Lecture 9)",
        "step1b_clahe.jpg              - CLAHE equalisation (Lecture 4)",
        "step2_filtered.jpg            - Median filtered (Lecture 6)",
        "step3_threshold.jpg           - Otsu + hole fill (Lecture 4)",
        "step4_morphology_bg.jpg       - Morphological opening (Lecture 9)",
        "step4b_border_cleared.jpg     - Border cleared",
        "step5a_distance_transform.jpg - Distance heatmap (Lecture 8)",
        "step5b_sure_foreground.jpg    - Sure foreground peaks (Lecture 8)",
        "step5b_final_output.jpg       - FINAL RESULT: Watershed count",
    ]
    for s in saved:
        print(f"  {s}")
    print("=" * 55)



# ─────────────────────────────────────────────────────────────────
# ENTRY POINT
# ─────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    # FINAL EVALUATION: Uses real microscopic blood smear image from BCCD dataset
    # (BloodImage_00275 - Hospital Clinic of Barcelona, CellaVision DM96 analyzer)
    # The synthetic generator is a FALLBACK ONLY for testing without real data.
    sample_img = 'BloodImage_00275_jpg.rf.850c4258ce35168b019485bf3b0229ee.jpg'
    if not os.path.exists(sample_img):
        create_synthetic_blood_smear(sample_img)
    process_image(sample_img)
