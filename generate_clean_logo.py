from PIL import Image, ImageOps, ImageEnhance
import os

src = r'C:\Users\maste\.gemini\antigravity-ide\brain\5fe2bdd7-5528-4d25-9bd8-a745c02350bc\.user_uploaded\media_1791629906782.jpg'
orig = Image.open(src).convert('RGBA')

# Crop to tight bounding box of the logo
gray = ImageOps.grayscale(orig.convert('RGB'))
inv = ImageOps.invert(gray)
thresh = inv.point(lambda p: 255 if p > 25 else 0)
bbox = thresh.getbbox()

# Add small clean 8px padding
pad = 8
crop_box = (max(0, bbox[0] - pad), max(0, bbox[1] - pad), min(orig.width, bbox[2] + pad), min(orig.height, bbox[3] + pad))
cropped = orig.crop(crop_box)

w, h = cropped.size

# 1. High-fidelity transparent original
# 2. High-fidelity dark navbar version (with crisp white/gold text)
pixels_orig = cropped.load()

# Create pure transparent version
img_light = Image.new('RGBA', (w, h), (0, 0, 0, 0))
pixels_light = img_light.load()

img_navbar = Image.new('RGBA', (w, h), (0, 0, 0, 0))
pixels_navbar = img_navbar.load()

for y in range(h):
    for x in range(w):
        r, g, b, a = pixels_orig[x, y]
        # Calculate distance from pure white (255, 255, 255)
        # Background is white
        if r > 235 and g > 235 and b > 235:
            # Completely transparent background
            continue
        elif r > 215 and g > 215 and b > 215:
            # Soft anti-aliasing edge
            alpha = int((255 - max(r, g, b)) * 6.0)
            alpha = max(0, min(255, alpha))
            pixels_light[x, y] = (r, g, b, alpha)
            pixels_navbar[x, y] = (255, 255, 255, alpha)
        else:
            # Determine color category
            # 1. Orange roof
            is_orange = (r > 165 and g > 80 and b < 80 and (r - b) > 80)
            # 2. Green tree
            is_green = (g > 65 and g >= r * 0.85 and b < 95)
            # 3. Text / Dark brand letters
            is_dark_text = (r < 140 and g < 140 and b < 140)

            if is_orange:
                # Vibrant warm orange roof
                pixels_light[x, y] = (r, g, b, 255)
                pixels_navbar[x, y] = (min(255, int(r * 1.08)), min(255, int(g * 1.05)), b, 255)
            elif is_green:
                # Tree foliage
                pixels_light[x, y] = (r, g, b, 255)
                pixels_navbar[x, y] = (min(255, int(r * 1.15)), min(255, int(g * 1.25)), min(255, int(b * 1.15)), 255)
            elif is_dark_text:
                # In original: dark charcoal
                pixels_light[x, y] = (25, 25, 25, 255)
                # In navbar: pristine bright warm ivory #FFFFFF so it looks stunning and 100% natural on dark forest green!
                pixels_navbar[x, y] = (255, 255, 255, 255)
            else:
                pixels_light[x, y] = (r, g, b, 255)
                pixels_navbar[x, y] = (255, 255, 255, 255)

out_dir = r'static\images'
os.makedirs(out_dir, exist_ok=True)

# Save the pristine Navbar transparent logo (Tree Green + Roof Orange + Text Clean White)
img_navbar.save(os.path.join(out_dir, 'kharka-logo-navbar.png'), 'PNG')
img_navbar.save(os.path.join(out_dir, 'kharka-logo-navbar.webp'), 'WEBP')

# Save the original light-bg transparent logo
img_light.save(os.path.join(out_dir, 'kharka-logo-light.png'), 'PNG')
img_light.save(os.path.join(out_dir, 'kharka-logo-light.webp'), 'WEBP')

print("Successfully created kharka-logo-navbar.png & kharka-logo-light.png!")
