# INTE 41312: Image Processing and Computer Graphics
## Practical 3: Image Processing Application
**Topic:** Automated Blood Smear Cell Counting & Analysis
**Student Index:** [Your Index Number Here]

---

### Slide 1: Introduction & Scenario
**The Real-World Problem**
* Medical laboratories manually count blood cells under a microscope using a hemocytometer.
* This process is slow, causes eye strain, and is prone to human error due to fatigue.

**Why Image Processing is Needed**
* An automated system can capture a 2D microscopic image and process it instantly.
* It eliminates illumination artifacts, separates overlapping cells, and provides an objective, instant cell count.

**Expected Outcome:** 
* A fully automated pipeline that inputs a noisy microscopic image and outputs an image with distinct cells color-coded and counted.

---

### Slide 2: Medical Applications (Why this matters)
**This automated pipeline can be directly applied to:**
* **Malaria Detection:** Identifying infected red blood cells automatically.
* **Cancer Screening Support:** Spotting abnormal white blood cell counts quickly (Leukemia).
* **Blood Disorder Analysis:** General Complete Blood Count (CBC) diagnostics.

---

### Slide 3: The Image Processing Pipeline (Flowchart)
*My image processing pipeline consists of 7 sequential steps:*

**Pipeline Flowchart:**
`1. Image Acquisition` $\rightarrow$ `2. Grayscale Conversion` $\rightarrow$ `3. Median Filtering` $\rightarrow$ `4. Otsu Thresholding` $\rightarrow$ `5. Morphological Opening` $\rightarrow$ `6. Watershed Segmentation` $\rightarrow$ `7. Connected Component Labeling`

1.  **Image Acquisition:** Microscope blood smear image is loaded into the system.
2.  **Grayscale Conversion:** RGB image is converted to grayscale to simplify intensity-based processing.
3.  **Median Filtering:** A $5 \times 5$ median filter removes salt-and-pepper noise while preserving cell edges.
4.  **Otsu Thresholding:** Automatically determines an optimal threshold to separate cells from background.
5.  **Morphological Opening:** Removes small noise particles and improves cell shape clarity.
6.  **Distance Transform + Watershed Segmentation:** Separates touching cells into individual objects for counting.
7.  **Connected Component Labeling / Counting:** Each segmented region is labeled and counted as one distinct cell.

*(Note for student: In PowerPoint, use "Insert -> SmartArt -> Process" to turn the flowchart steps above into nice visual boxes with arrows).*

---

### Slide 4: Step 1, 2 & 3 - Acquisition & Preprocessing
*(Insert Image Here: `step0_original.jpg` side-by-side with `step2_filtered.jpg`)*

**Explanation:**
* The original image contains simulated noise and lighting variations.
* **Lecture 6 Application:** I applied a **Median Filter**. This non-linear filter removes salt-and-pepper noise without blurring the sharp edges of the blood cells.

---

### Slide 5: Step 4 & 5 - Thresholding & Morphology
*(Insert Image Here: `step3_threshold.jpg` side-by-side with `step4_morphology_bg.jpg`)*

**Explanation:**
* **Lecture 4 Application:** **Otsu's Global Thresholding** automatically finds the perfect threshold to separate the cells into a binary mask.
* **Lecture 9 Application:** **Morphological Opening** (Erosion followed by Dilation) cleans up tiny non-cell debris and smooths the boundaries.

---

### Slide 6: Step 6 - Advanced Segmentation
*(Insert Image Here: `step5a_distance_transform.jpg`)*

**Explanation:**
* **Lecture 8 Application:** When cells overlap, standard thresholding merges them into one blob.
* The **Distance Transform** finds the strict "center peaks" of overlapping cells, giving us accurate markers.
* The **Watershed Algorithm** uses these markers to separate touching cells into individual objects for counting.

---

### Slide 7: Step 7 - Connected Component Labeling (Final Result)
*(Insert Image Here: `step5b_final_output.jpg`)*

**Explanation:**
* **Connected Component Labeling** assigns a unique ID to every single separated cell.
* Each segmented region is labeled, drawn with a boundary, and counted as one cell.
* **Result:** The exact Total Cell Count is instantly displayed on the screen!

---

### Slide 8: Python Code Implementation 
*(Copy and paste a snippet of your Python code here)*

```python
# Core Pipeline Snippet
# Lecture 6: Filtering
filtered = cv2.medianBlur(gray, 5)

# Lecture 4: Otsu Thresholding
ret, thresh = cv2.threshold(filtered, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)

# Lecture 9: Morphology
kernel = np.ones((3,3), np.uint8)
opening = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, kernel, iterations=2)

# Lecture 8: Distance Transform for Watershed
dist_transform = cv2.distanceTransform(opening, cv2.DIST_L2, 5)
```

---

### Slide 9: Limitations & Conclusion

**System Limitations**
* Sensitive to extreme lighting conditions (may require Histogram Equalization).
* Requires high-quality microscope focus.
* Highly complex overlapping cell clusters may still merge occasionally.

**Conclusion**
* Image Processing effectively automates tedious medical tasks.
* Combining spatial filters, point operations, and morphology creates a highly robust diagnostic tool.
* **Thank You.**
