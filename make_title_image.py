from PIL import Image, ImageDraw, ImageOps
import os

input_path = r"D:\3rd year\Image\Project\step5b_final_output.jpg"
out_path = r"D:\3rd year\Image\Project\Title_Slide_Image.png"

if os.path.exists(input_path):
    img = Image.open(input_path).convert("RGBA")
    
    # Resize slightly for a title slide
    target_size = (800, 600)
    img.thumbnail((800, 800), Image.Resampling.LANCZOS)
    
    # We will create a rounded rectangle mask for a highly professional look
    mask = Image.new("L", img.size, 0)
    draw = ImageDraw.Draw(mask)
    
    # Corner radius
    rad = 60
    draw.rounded_rectangle((0, 0, img.size[0], img.size[1]), radius=rad, fill=255)
    
    # Apply mask
    rounded_img = Image.new("RGBA", img.size)
    rounded_img.paste(img, (0,0), mask=mask)
    
    # Add a clean professional border
    border = Image.new("RGBA", img.size, (0, 0, 0, 0))
    border_draw = ImageDraw.Draw(border)
    border_draw.rounded_rectangle((2, 2, img.size[0]-3, img.size[1]-3), radius=rad, outline=(30, 139, 76), width=6) # Green accent border
    
    final_img = Image.alpha_composite(rounded_img, border)
    
    final_img.save(out_path)
    print(f"Success! Image saved to {out_path}")
else:
    print("Error: Could not find the input image.")
