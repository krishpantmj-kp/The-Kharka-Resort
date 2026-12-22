"""
Professional Resort Photography Enhancement Pipeline (Natural & Soft Light Edition)
Applies soft dynamic range balancing, gentle highlight recovery, subtle natural warmth,
and clean, eye-pleasing hospitality grading without artificial over-sharpening or blinding glare.
"""

import os
from PIL import Image, ImageEnhance, ImageFilter

def enhance_resort_photo(input_path, output_base, max_width=1600):
    """
    Applies luxury hospitality color grading & soft natural balance.
    """
    im = Image.open(input_path).convert('RGB')
    orig_w, orig_h = im.size
    
    # 1. Optimal resolution scaling without harsh digital stretching
    if orig_w > max_width or orig_h > max_width:
        ratio = min(max_width / orig_w, max_width / orig_h)
        new_w = int(orig_w * ratio)
        new_h = int(orig_h * ratio)
        im = im.resize((new_w, new_h), Image.Resampling.LANCZOS)
    elif orig_w < 1200:
        target_w = min(1600, int(orig_w * 1.5))
        target_h = int(orig_h * (target_w / orig_w))
        im = im.resize((target_w, target_h), Image.Resampling.LANCZOS)
    
    # 2. Soft Highlight Recovery & Gentle Midtone Lift (prevents blinding glare)
    def soften_curve(val):
        f = val / 255.0
        f_soft = f ** 0.95
        if f_soft > 0.92:
            f_soft = 0.92 + (f_soft - 0.92) * 0.65
        return min(255, max(0, int(f_soft * 255)))

    im = im.point(soften_curve)
    
    # 3. Gentle Natural Vibrance & Color Balance (1.04x)
    color_enhancer = ImageEnhance.Color(im)
    im = color_enhancer.enhance(1.04)
    
    # 4. Balanced Contrast (1.02x)
    contrast_enhancer = ImageEnhance.Contrast(im)
    im = contrast_enhancer.enhance(1.02)
    
    # 5. Soft Warm Golden Tone Shift for Luxury Ambiance
    r, g, b = im.split()
    r = r.point(lambda i: min(255, int(i * 1.015)))
    g = g.point(lambda i: min(255, int(i * 1.005)))
    b = b.point(lambda i: max(0, int(i * 0.992)))
    im_graded = Image.merge('RGB', (r, g, b))
    
    # 6. Smooth, subtle clarity without harsh halos or digital grain
    im_final = im_graded.filter(ImageFilter.UnsharpMask(radius=0.9, percent=35, threshold=2))
    
    # Save optimized JPG and WebP
    jpg_path = output_base + ".jpg"
    webp_path = output_base + ".webp"
    
    im_final.save(jpg_path, 'JPEG', quality=90, optimize=True, progressive=True)
    im_final.save(webp_path, 'WEBP', quality=88, method=6)
    
    print(f"Enhanced (Soft & Natural) -> {os.path.basename(jpg_path)} ({im_final.size[0]}x{im_final.size[1]})")

def main():
    src_dir = r"C:\Users\maste\.gemini\antigravity-ide\brain\5fe2bdd7-5528-4d25-9bd8-a745c02350bc\.user_uploaded"
    static_img_dir = r"c:\Users\maste\OneDrive\Desktop\The Kharka Resort\static\images"
    
    tasks = [
        # Accommodation & Garden Photos
        (os.path.join(src_dir, 'media_1791633167715.jpg'), os.path.join(static_img_dir, 'resort-brick-cottage-exterior')),
        (os.path.join(src_dir, 'media_1791633167686.jpg'), os.path.join(static_img_dir, 'resort-garden-canopy-suite')),
        (os.path.join(src_dir, 'media_1791633167660.jpg'), os.path.join(static_img_dir, 'resort-covered-gazebo-patio')),
        (os.path.join(src_dir, 'media_1791633167638.jpg'), os.path.join(static_img_dir, 'resort-vintage-bicycle-garden')),
        (os.path.join(src_dir, 'media_1791633167613.jpg'), os.path.join(static_img_dir, 'resort-front-cottage-entrance')),
        
        # Authentic Venue & Interior Photos
        (os.path.join(src_dir, 'media_1791629709177.jpg'), os.path.join(static_img_dir, 'photo1-music-stage')),
        (os.path.join(src_dir, 'media_1791629726983.jpg'), os.path.join(static_img_dir, 'photo2-garden-walkway')),
        (os.path.join(src_dir, 'media_1791629731081.jpg'), os.path.join(static_img_dir, 'photo3-restaurant-interior')),
        (os.path.join(src_dir, 'media_1791629735568.jpg'), os.path.join(static_img_dir, 'photo4-outdoor-lounge')),
        (os.path.join(src_dir, 'media_1791629739379.jpg'), os.path.join(static_img_dir, 'photo5-restaurant-wide-ambience')),
    ]
    
    for in_p, out_b in tasks:
        if os.path.exists(in_p):
            enhance_resort_photo(in_p, out_b)
        else:
            print(f"Skipping missing: {in_p}")

if __name__ == '__main__':
    main()
