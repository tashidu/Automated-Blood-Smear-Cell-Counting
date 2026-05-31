from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
import os

def create_presentation():
    # Create presentation
    prs = Presentation()
    
    # Define slide layouts
    title_slide_layout = prs.slide_layouts[0]
    bullet_slide_layout = prs.slide_layouts[1]
    picture_slide_layout = prs.slide_layouts[5] # Title only, good for large pictures

    # Helper function to format titles
    def format_title(title_shape):
        if title_shape and title_shape.text_frame:
            for p in title_shape.text_frame.paragraphs:
                p.font.size = Pt(36)
                p.font.bold = True
                p.font.color.rgb = RGBColor(0, 51, 102) # Dark blue

    # Slide 1: Title Slide
    slide = prs.slides.add_slide(title_slide_layout)
    title = slide.shapes.title
    subtitle = slide.placeholders[1]
    title.text = "INTE 41312: Image Processing and Computer Graphics\nPractical 3: Image Processing Application"
    format_title(title)
    subtitle.text = "Automated Blood Smear Cell Counting & Analysis\nStudent Index: [Enter Your Index Here]"
    
    # Slide 2: Medical Applications
    slide = prs.slides.add_slide(bullet_slide_layout)
    title = slide.shapes.title
    title.text = "1. Medical Applications (Why this matters)"
    format_title(title)
    tf = slide.placeholders[1].text_frame
    p = tf.paragraphs[0]
    p.text = "This automated pipeline can be directly applied to:"
    p.font.bold = True
    p = tf.add_paragraph()
    p.text = "Malaria Detection: Identifying infected red blood cells automatically."
    p.level = 1
    p = tf.add_paragraph()
    p.text = "Cancer Screening Support: Spotting abnormal white blood cell counts quickly (Leukemia)."
    p.level = 1
    p = tf.add_paragraph()
    p.text = "Blood Disorder Analysis: General Complete Blood Count (CBC) diagnostics."
    p.level = 1

    # Slide 3: Pipeline Flowchart
    slide = prs.slides.add_slide(bullet_slide_layout)
    title = slide.shapes.title
    title.text = "2. The Image Processing Pipeline (7 Steps)"
    format_title(title)
    tf = slide.placeholders[1].text_frame
    p = tf.paragraphs[0]
    p.text = "Pipeline: Acquisition -> Gray -> Median Blur -> Otsu Threshold -> Morphology -> Watershed -> Component Labeling"
    p.font.bold = True
    
    steps = [
        "1. Image Acquisition: Microscope blood smear image is loaded into the system.",
        "2. Grayscale Conversion: Converted to grayscale to simplify intensity-based processing.",
        "3. Median Filtering: A 5x5 median filter removes noise while preserving cell edges.",
        "4. Otsu Thresholding: Automatically determines optimal threshold to separate cells.",
        "5. Morphological Opening: Removes small noise particles and improves cell shape clarity.",
        "6. Distance Transform + Watershed Segmentation: Separates touching cells into individual objects.",
        "7. Connected Component Labeling / Counting: Each segmented cell is labeled and counted."
    ]
    for step in steps:
        p = tf.add_paragraph()
        p.text = step
        p.level = 0
        p.font.size = Pt(16)

    # Helper to add image slides
    def add_image_slide(title_text, img_path, description, is_two_images=False, img_path2=None, desc2=None):
        slide = prs.slides.add_slide(picture_slide_layout)
        title = slide.shapes.title
        title.text = title_text
        format_title(title)
        
        if is_two_images and img_path2:
            if os.path.exists(img_path):
                slide.shapes.add_picture(img_path, Inches(0.5), Inches(1.5), width=Inches(4.2))
                txBox = slide.shapes.add_textbox(Inches(0.5), Inches(4.5), Inches(4.2), Inches(1))
                txBox.text_frame.text = description
            if os.path.exists(img_path2):
                slide.shapes.add_picture(img_path2, Inches(5.0), Inches(1.5), width=Inches(4.2))
                txBox2 = slide.shapes.add_textbox(Inches(5.0), Inches(4.5), Inches(4.2), Inches(1))
                txBox2.text_frame.text = desc2
        else:
            if os.path.exists(img_path):
                slide.shapes.add_picture(img_path, Inches(2), Inches(1.5), width=Inches(6))
                txBox = slide.shapes.add_textbox(Inches(1), Inches(6), Inches(8), Inches(1))
                txBox.text_frame.text = description
                txBox.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER

    # Slide 4: Step 1, 2, 3
    add_image_slide("3. Acquisition & Preprocessing", 
                    "step0_original.jpg", "Step 1: Original Image",
                    True,
                    "step2_filtered.jpg", "Step 3: Median Filtering applied to remove noise")

    # Slide 5: Step 4, 5
    add_image_slide("4. Thresholding & Morphology", 
                    "step3_threshold.jpg", "Step 4: Otsu's Thresholding (Binarization)",
                    True,
                    "step4_morphology_bg.jpg", "Step 5: Morphology (Opening & Dilation)")
                    
    # Slide 6: Step 6
    add_image_slide("5. Advanced Segmentation", 
                    "step5a_distance_transform.jpg", 
                    "Step 6: Distance Transform finds centers to separate touching cells")

    # Slide 7: Step 7
    add_image_slide("6. Connected Component Labeling", 
                    "step5b_final_output.jpg", 
                    "Step 7: Each segmented region is labeled and counted as one cell.")

    # Slide 8: Code
    slide = prs.slides.add_slide(bullet_slide_layout)
    title = slide.shapes.title
    title.text = "7. Python Code Implementation"
    format_title(title)
    tf = slide.placeholders[1].text_frame
    p = tf.paragraphs[0]
    p.text = "The solution is fully implemented in Python using OpenCV."
    
    code_lines = [
        "filtered = cv2.medianBlur(gray, 5) # Lecture 6",
        "ret, thresh = cv2.threshold(filtered, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU) # Lecture 4",
        "opening = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, kernel, iterations=2) # Lecture 9",
        "dist_transform = cv2.distanceTransform(opening, cv2.DIST_L2, 5) # Lecture 8"
    ]
    for line in code_lines:
        p = tf.add_paragraph()
        p.text = line
        p.level = 1
        p.font.name = 'Courier New'

    # Slide 9: Evaluation Metrics
    slide = prs.slides.add_slide(bullet_slide_layout)
    title = slide.shapes.title
    title.text = "8. Evaluation Metrics"
    format_title(title)
    tf = slide.placeholders[1].text_frame
    
    p = tf.paragraphs[0]
    p.text = "System Performance Metrics:"
    p.font.bold = True
    
    metrics = [
        "Accuracy: Compare automated count vs. manual hemocytometer count.",
        "Error Rate: Percentage of falsely merged or split cells.",
        "Precision & Recall: Assessing correct cell identification rates."
    ]
    for metric in metrics:
        p = tf.add_paragraph()
        p.text = metric
        p.level = 1
        
    # Slide 10: Limitations & Conclusion
    slide = prs.slides.add_slide(bullet_slide_layout)
    title = slide.shapes.title
    title.text = "9. Limitations & Conclusion"
    format_title(title)
    tf = slide.placeholders[1].text_frame
    
    p = tf.paragraphs[0]
    p.text = "System Limitations"
    p.font.bold = True
    
    limits = [
        "Sensitive to extreme lighting conditions (noise affects segmentation).",
        "Requires high-quality microscope focus.",
        "Highly complex overlapping cell clusters may still merge occasionally."
    ]
    for lim in limits:
        p = tf.add_paragraph()
        p.text = lim
        p.level = 1

    p = tf.add_paragraph()
    p.text = "Conclusion"
    p.font.bold = True
    
    concs = [
        "Image Processing effectively automates tedious medical tasks.",
        "Combining spatial filters, point operations, and morphology creates a highly robust tool.",
        "Thank You."
    ]
    for c in concs:
        p = tf.add_paragraph()
        p.text = c
        p.level = 1
        
    prs.save('Practical3_Presentation_V5.pptx')
    print("Successfully generated Practical3_Presentation_V5.pptx")

if __name__ == '__main__':
    create_presentation()
