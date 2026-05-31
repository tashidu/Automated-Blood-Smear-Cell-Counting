from PIL import Image, ImageDraw, ImageFont
import os

# Create a blank white image (16:9 aspect ratio, 1280x720)
W, H = 1280, 720
img = Image.new('RGB', (W, H), color=(255, 255, 255))
draw = ImageDraw.Draw(img)

# Colors
DARK_NAVY = (26, 46, 74)
MID_BLUE = (44, 95, 158)
LIGHT_GRAY = (108, 117, 125)
TEXT_DARK = (28, 43, 58)

# Load fonts (using default if custom not found)
try:
    font_title = ImageFont.truetype("arialbd.ttf", 52)
    font_subtitle = ImageFont.truetype("ariali.ttf", 24)
    font_normal = ImageFont.truetype("arial.ttf", 20)
    font_bold = ImageFont.truetype("arialbd.ttf", 20)
except:
    font_title = ImageFont.load_default()
    font_subtitle = ImageFont.load_default()
    font_normal = ImageFont.load_default()
    font_bold = ImageFont.load_default()

# Draw Top Band
draw.rectangle([0, 0, W, 50], fill=DARK_NAVY)
draw.text((40, 10), "INTE 41312 – Image Processing and Computer Graphics  |  Practical 3 (2026)", fill=(214, 228, 247), font=font_normal)

# Blue accent block left
draw.rectangle([0, 50, 18, 550], fill=MID_BLUE)

# Texts
title_text = "Automated Blood Smear\nCell Counting"
draw.text((40, 90), title_text, fill=DARK_NAVY, font=font_title)

subtitle_text = "A Classical Image Processing Pipeline for\nMicroscopic Medical Diagnostics"
draw.text((40, 240), subtitle_text, fill=MID_BLUE, font=font_subtitle)

draw.line([(40, 310), (600, 310)], fill=MID_BLUE, width=3)

# Info Grid
y_start = 340
draw.text((40, y_start), "Course", fill=LIGHT_GRAY, font=font_bold)
draw.text((40, y_start + 30), "INTE 41312", fill=TEXT_DARK, font=font_bold)

draw.text((300, y_start), "Practical", fill=LIGHT_GRAY, font=font_bold)
draw.text((300, y_start + 30), "Practical 3  –  2026", fill=TEXT_DARK, font=font_bold)

draw.text((40, y_start + 80), "Student", fill=LIGHT_GRAY, font=font_bold)
draw.text((40, y_start + 110), "[Your Name]\n[Index Number]", fill=TEXT_DARK, font=font_bold)

draw.text((300, y_start + 80), "Supervisor", fill=LIGHT_GRAY, font=font_bold)
draw.text((300, y_start + 110), "Ms. Umaya Balagalla", fill=TEXT_DARK, font=font_bold)

# Paste Blood Smear Image on the Right
img_path = "step5b_final_output.jpg"
if os.path.exists(img_path):
    blood_img = Image.open(img_path)
    # Resize keeping aspect ratio
    target_w, target_h = 600, 450
    blood_img.thumbnail((target_w, target_h))
    
    # Draw a border rectangle
    x_offset = 640
    y_offset = 120
    draw.rectangle([x_offset - 5, y_offset - 5, x_offset + blood_img.width + 5, y_offset + blood_img.height + 5], fill=(236, 240, 244), outline=(213, 216, 220), width=2)
    
    img.paste(blood_img, (x_offset, y_offset))

# Save image
out_path = "Slide1_Title.png"
img.save(out_path)
print(f"Slide image saved to {out_path}")
