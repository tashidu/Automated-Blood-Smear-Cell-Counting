from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math

W, H = 1920, 1080
img = Image.new('RGB', (W, H))
draw = ImageDraw.Draw(img)

# 1. Create a beautiful deep medical blue/teal gradient background
for y in range(H):
    # Gradient from deep navy to soft teal
    ratio = y / H
    r = int(10 + ratio * 15)
    g = int(25 + ratio * 65)
    b = int(45 + ratio * 85)
    draw.line([(0, y), (W, y)], fill=(r, g, b))

# 2. Add some subtle glowing background elements
glow = Image.new('RGBA', (W, H), (0,0,0,0))
glow_draw = ImageDraw.Draw(glow)
glow_draw.ellipse((1200, -200, 2200, 800), fill=(40, 150, 180, 20))
glow_draw.ellipse((-300, 400, 700, 1400), fill=(30, 100, 150, 30))
glow = glow.filter(ImageFilter.GaussianBlur(100))
img.paste(glow, (0,0), glow)

draw = ImageDraw.Draw(img, 'RGBA')

# The 11 steps
steps = [
    "Input Blood Smear Image",
    "Grayscale Conversion",
    "CLAHE Contrast Enhancement",
    "Median Filtering (Noise Removal)",
    "Otsu Thresholding (Binarization)",
    "Morphological Opening",
    "Border Clearing",
    "Distance Transform",
    "Watershed Segmentation",
    "Area & Shape Filtering",
    "Final Cell Detection & Counting"
]

# 3. Draw the vertical pipeline
x_node = 400
y_start = 120
y_gap = 80
node_radius = 12

# Draw the vertical connecting line first
draw.line([(x_node, y_start), (x_node, y_start + y_gap * (len(steps)-1))], fill=(100, 200, 220, 150), width=4)

# Try to use a nice font, fallback to default if not found
try:
    # Use a standard Windows font (Arial or Segoe UI)
    title_font = ImageFont.truetype("arialbd.ttf", 48)
    step_font = ImageFont.truetype("arial.ttf", 36)
except IOError:
    title_font = ImageFont.load_default()
    step_font = ImageFont.load_default()

# Draw title
draw.text((x_node - 200, 40), "Complete Image Processing Pipeline", font=title_font, fill=(255, 255, 255, 230))

# Draw nodes and text
for i, text in enumerate(steps):
    y = y_start + i * y_gap
    
    # Draw glowing node
    draw.ellipse((x_node - node_radius - 4, y - node_radius - 4, x_node + node_radius + 4, y + node_radius + 4), fill=(0, 255, 200, 50))
    draw.ellipse((x_node - node_radius, y - node_radius, x_node + node_radius, y + node_radius), fill=(255, 255, 255, 255), outline=(0, 200, 220, 255), width=3)
    
    # Draw text box
    # We will just write the text beautifully
    text_x = x_node + 50
    
    # Highlight the first and last step slightly differently
    if i == 0 or i == len(steps) - 1:
        draw.text((text_x, y - 20), text, font=step_font, fill=(0, 255, 200, 255))
    else:
        draw.text((text_x, y - 20), text, font=step_font, fill=(240, 245, 250, 255))
        
    # Draw downward arrows between nodes
    if i < len(steps) - 1:
        arrow_y = y + y_gap/2
        # simple downward chevron
        draw.line([(x_node - 6, arrow_y - 4), (x_node, arrow_y + 4), (x_node + 6, arrow_y - 4)], fill=(255, 255, 255, 180), width=3)

# Save the final masterpiece
out_path = r"D:\3rd year\Image\Project\Beautiful_Slide4.png"
img.save(out_path)
print(f"Beautiful graphic saved to {out_path}")
