from PIL import Image, ImageDraw, ImageFilter
import math

# Create a 16:9 1080p image
W, H = 1920, 1080
img = Image.new('RGB', (W, H), color=(255, 255, 255))
draw = ImageDraw.Draw(img)

# Generate a subtle blue/teal gradient on the right side
for x in range(W):
    for y in range(H):
        # Calculate distance from top right corner
        dx = x - W
        dy = y - 0
        dist = math.sqrt(dx*dx + dy*dy)
        
        # Fade effect
        intensity = max(0, 1.0 - (dist / (W * 0.8)))
        
        r = int(255 - (intensity * 40))
        g = int(255 - (intensity * 25))
        b = int(255 - (intensity * 10))
        
        img.putpixel((x, y), (r, g, b))

# Add some geometric tech/medical connecting lines & nodes on the right
nodes = [
    (1400, 200), (1600, 300), (1300, 500), (1700, 600),
    (1500, 800), (1200, 700), (1800, 900), (1650, 450),
    (1100, 350)
]

# Draw connecting lines
for i in range(len(nodes)):
    for j in range(i+1, len(nodes)):
        dist = math.sqrt((nodes[i][0]-nodes[j][0])**2 + (nodes[i][1]-nodes[j][1])**2)
        if dist < 450:
            draw.line([nodes[i], nodes[j]], fill=(180, 200, 220), width=2)

# Draw nodes (circles)
for nx, ny in nodes:
    draw.ellipse([nx-15, ny-15, nx+15, ny+15], fill=(240, 248, 255), outline=(150, 180, 210), width=3)
    draw.ellipse([nx-4, ny-4, nx+4, ny+4], fill=(100, 140, 180))

# Add a few subtle large "cell" shapes floating in the background
draw.ellipse([1600-150, 100-150, 1600+150, 100+150], outline=(220, 230, 240), width=8)
draw.ellipse([1300-100, 850-100, 1300+100, 850+100], outline=(230, 240, 245), width=5)
draw.ellipse([1800-200, 700-200, 1800+200, 700+200], outline=(215, 225, 235), width=10)

# Apply a slight blur for a soft, professional look
img = img.filter(ImageFilter.GaussianBlur(2))

# Save directly to D: drive
out_path = r"D:\3rd year\Image\Project\Clean_Slide_Background.png"
img.save(out_path)
print(f"Background successfully generated and saved to: {out_path}")
