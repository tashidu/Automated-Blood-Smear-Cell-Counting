import matplotlib.pyplot as plt
import matplotlib.patches as patches

# The 11 steps of the pipeline
steps = [
    "Input Blood Smear Image",
    "Grayscale Conversion\n(Lecture 9)",
    "CLAHE Contrast Enhancement\n(Fix 1)",
    "Median Filtering\n(Noise Removal - Lecture 6)",
    "Otsu Thresholding\n(Binarization - Lecture 4)",
    "Morphological Opening\n(Lecture 9)",
    "Border Clearing\n(Fix 2)",
    "Distance Transform\n(Lecture 8)",
    "Watershed Segmentation\n(Lecture 8)",
    "Area & Shape Filtering\n(Fix 3)",
    "Final Cell Detection & Counting"
]

fig, ax = plt.subplots(figsize=(8, 12))
ax.axis('off')

# Set coordinates and dimensions
box_width = 0.7
box_height = 0.05
y_start = 0.95
y_gap = 0.085

# Colors for different stages
colors = [
    '#E0F7FA', # Input
    '#BBDEFB', '#BBDEFB', '#BBDEFB', # Pre-processing
    '#FFF9C4', '#FFF9C4', '#FFF9C4', # Morphology / Threshold
    '#FFCDD2', '#FFCDD2', # Segmentation
    '#C8E6C9', '#C8E6C9'  # Final
]

edge_colors = [
    '#00ACC1',
    '#1E88E5', '#1E88E5', '#1E88E5',
    '#FBC02D', '#FBC02D', '#FBC02D',
    '#E53935', '#E53935',
    '#43A047', '#43A047'
]

for i, text in enumerate(steps):
    y = y_start - i * y_gap
    
    # Draw box
    box = patches.FancyBboxPatch(
        (0.5 - box_width/2, y - box_height/2),
        box_width, box_height,
        boxstyle="round,pad=0.02",
        fc=colors[i],
        ec=edge_colors[i],
        lw=2
    )
    ax.add_patch(box)
    
    # Add text
    font_weight = 'bold' if i == 0 or i == 10 else 'normal'
    font_size = 12 if '\n' not in text else 10
    
    ax.text(0.5, y, text, ha='center', va='center', fontsize=font_size, fontweight=font_weight, color='#263238')
    
    # Draw arrow down to next box
    if i < len(steps) - 1:
        ax.annotate('', 
                    xy=(0.5, y - box_height/2 - 0.01), 
                    xytext=(0.5, y - box_height/2 - y_gap + box_height + 0.01),
                    arrowprops=dict(arrowstyle="<-", color='#78909C', lw=2))

plt.title("Complete Image Processing Pipeline", fontsize=18, fontweight='bold', color='#1A237E', pad=20)
plt.tight_layout()

out_path = r"D:\3rd year\Image\Project\Pipeline_Flowchart.png"
plt.savefig(out_path, dpi=300, bbox_inches='tight', facecolor='white')
print(f"Flowchart successfully saved to {out_path}")
