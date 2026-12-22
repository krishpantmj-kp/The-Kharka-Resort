"""
Gentle, Natural & Soft Luxury Hospitality Photo Processing Pipeline
Reduces harshness, lowers over-saturation, softens over-bright glare,
and produces elegant, natural, eye-pleasing resort photography.
"""

import os
from PIL import Image, ImageEnhance, ImageFilter, ImageOps

src_dir = r"C:\Users\maste\.gemini\antigravity-ide\brain\5fe2bdd7-5528-4d25-9bd8-a745c02350bc\.user_uploaded"
static_img_dir = r"c:\Users\maste\OneDrive\Desktop\The Kharka Resort\static\images"
media_gallery_dir = r"c:\Users\maste\OneDrive\Desktop\The Kharka Resort\media\gallery"

os.makedirs(static_img_dir, exist_ok=True)
os.makedirs(media_gallery_dir, exist_ok=True)

def process_soft_natural_photo(input_path, output_bases, max_width=1600, gentle_warmth=True):
    """
    Process raw/high-res photos to look soft, natural, light, and comfortable on the eyes.
    Avoids artificial over-sharpening, harsh contrast, and blown-out highlights.
    """
    im = Image.open(input_path).convert('RGB')
    orig_w, orig_h = im.size
    
    # 1. Scale smoothly to optimal web resolution without exaggerated stretching
    if orig_w > max_width or orig_h > max_width:
        ratio = min(max_width / orig_w, max_width / orig_h)
        new_w = int(orig_w * ratio)
        new_h = int(orig_h * ratio)
        im = im.resize((new_w, new_h), Image.Resampling.LANCZOS)
    elif orig_w < 1200 and orig_w < orig_h: # portrait scaling
        target_h = min(1600, int(orig_h * 1.5))
        target_w = int(orig_w * (target_h / orig_h))
        im = im.resize((target_w, target_h), Image.Resampling.LANCZOS)
    elif orig_w < 1200: # landscape scaling
        target_w = min(1600, int(orig_w * 1.5))
        target_h = int(orig_h * (target_w / orig_w))
        im = im.resize((target_w, target_h), Image.Resampling.LANCZOS)
        
    # 2. Gentle highlight recovery & shadow lift (soft tone mapping)
    # Using a soft gamma / curve to gently roll off harsh glare
    def soften_curve(val):
        # Slightly compresses peak whites (240-255) to prevent blinding glare
        # and gently lifts midtones for a pleasant, airy, soft aesthetic
        f = val / 255.0
        # Gentle S-curve with soft highlight compression
        f_soft = f ** 0.95
        if f_soft > 0.92:
            f_soft = 0.92 + (f_soft - 0.92) * 0.65
        return min(255, max(0, int(f_soft * 255)))

    im = im.point(soften_curve)

    # 3. Soft Natural Color (gentle 1.03 - 1.05x, not oversaturated 1.25x)
    color_enhancer = ImageEnhance.Color(im)
    im = color_enhancer.enhance(1.04)

    # 4. Balanced Natural Contrast (1.02x instead of harsh 1.10x)
    contrast_enhancer = ImageEnhance.Contrast(im)
    im = contrast_enhancer.enhance(1.02)

    # 5. Soft Warm Ambience (Subtle luxury glow, not orange/burned)
    if gentle_warmth:
        r, g, b = im.split()
        r = r.point(lambda i: min(255, int(i * 1.015)))
        g = g.point(lambda i: min(255, int(i * 1.005)))
        b = b.point(lambda i: max(0, int(i * 0.992)))
        im = Image.merge('RGB', (r, g, b))

    # 6. Very gentle, natural clarity (no harsh halo or over-4K digital grain)
    im_final = im.filter(ImageFilter.UnsharpMask(radius=0.9, percent=35, threshold=2))

    for out_base in output_bases:
        jpg_path = out_base + ".jpg"
        webp_path = out_base + ".webp"
        im_final.save(jpg_path, 'JPEG', quality=90, optimize=True, progressive=True)
        im_final.save(webp_path, 'WEBP', quality=88, method=6)
        print(f"Saved: {os.path.basename(jpg_path)} ({im_final.size[0]}x{im_final.size[1]})")

def process_hero_sunset():
    """
    Specially processes the sunset archway hero to remove harsh glare,
    over-sharpened edges, and blinding highlights while maintaining serene beauty.
    """
    hero_src = os.path.join(src_dir, 'media_1791632384325.jpg')
    if not os.path.exists(hero_src):
        print("Hero source not found!")
        return

    orig = Image.open(hero_src).convert('RGB')
    
    # 4K & Desktop sizes (smooth, clean, soft highlight tones)
    hero_4k = orig.resize((2560, 1440), Image.Resampling.LANCZOS)
    
    # Soften sunset glare so it's not blindingly bright
    def hero_soft_curve(val):
        f = val / 255.0
        # Soften extreme bright spots so text on top is easy to read
        if f > 0.85:
            f = 0.85 + (f - 0.85) * 0.5
        return min(255, max(0, int(f * 255)))

    hero_4k = hero_4k.point(hero_soft_curve)
    hero_4k = ImageEnhance.Color(hero_4k).enhance(1.05)
    hero_4k = ImageEnhance.Contrast(hero_4k).enhance(1.02)
    # Subtle natural warm tone
    r, g, b = hero_4k.split()
    r = r.point(lambda i: min(255, int(i * 1.015)))
    g = g.point(lambda i: min(255, int(i * 1.005)))
    b = b.point(lambda i: max(0, int(i * 0.990)))
    hero_4k = Image.merge('RGB', (r, g, b))
    # Soft clarity
    hero_4k = hero_4k.filter(ImageFilter.UnsharpMask(radius=1.0, percent=30, threshold=2))

    # Save 4k & standard desktop hero
    for name in ['hero-archway-sunset-4k', 'hero-garden-archway-4k']:
        jpg_p = os.path.join(static_img_dir, name + ".jpg")
        webp_p = os.path.join(static_img_dir, name + ".webp")
        hero_4k.save(jpg_p, 'JPEG', quality=90, optimize=True, progressive=True)
        hero_4k.save(webp_p, 'WEBP', quality=88, method=6)
        print(f"Saved Hero: {name}")

    # Mobile portrait hero (1080 x 1920)
    w, h = orig.size
    portrait_w = int(h * (9 / 16))
    offset_x = (w - portrait_w) // 2
    mobile_crop = orig.crop((offset_x, 0, offset_x + portrait_w, h))
    mobile_img = mobile_crop.resize((1080, 1920), Image.Resampling.LANCZOS)
    mobile_img = mobile_img.point(hero_soft_curve)
    mobile_img = ImageEnhance.Color(mobile_img).enhance(1.05)
    mobile_img = ImageEnhance.Contrast(mobile_img).enhance(1.02)
    r, g, b = mobile_img.split()
    r = r.point(lambda i: min(255, int(i * 1.015)))
    g = g.point(lambda i: min(255, int(i * 1.005)))
    b = b.point(lambda i: max(0, int(i * 0.990)))
    mobile_img = Image.merge('RGB', (r, g, b))
    mobile_img = mobile_img.filter(ImageFilter.UnsharpMask(radius=0.9, percent=30, threshold=2))

    mobile_jpg = os.path.join(static_img_dir, "hero-archway-sunset-mobile.jpg")
    mobile_webp = os.path.join(static_img_dir, "hero-archway-sunset-mobile.webp")
    mobile_img.save(mobile_jpg, 'JPEG', quality=90, optimize=True)
    mobile_img.save(mobile_webp, 'WEBP', quality=88, method=6)
    print("Saved Hero Mobile")

def main():
    print("Processing Hero Sunset Archway...")
    process_hero_sunset()

    print("\nProcessing Resort Gallery & Content Photos...")
    tasks = [
        # Accommodation & Cottage Photos
        ('media_1791633167715.jpg', [
            os.path.join(static_img_dir, 'resort-brick-cottage-exterior'),
            os.path.join(media_gallery_dir, 'resort-brick-cottage-exterior')
        ]),
        ('media_1791633167686.jpg', [
            os.path.join(static_img_dir, 'resort-garden-canopy-suite'),
            os.path.join(media_gallery_dir, 'resort-garden-canopy-suite')
        ]),
        ('media_1791633167660.jpg', [
            os.path.join(static_img_dir, 'resort-covered-gazebo-patio'),
            os.path.join(media_gallery_dir, 'resort-covered-gazebo-patio')
        ]),
        ('media_1791633167638.jpg', [
            os.path.join(static_img_dir, 'resort-vintage-bicycle-garden'),
            os.path.join(media_gallery_dir, 'resort-vintage-bicycle-garden')
        ]),
        ('media_1791633167613.jpg', [
            os.path.join(static_img_dir, 'resort-front-cottage-entrance'),
            os.path.join(media_gallery_dir, 'resort-front-cottage-entrance')
        ]),

        # Venue, Dining & Feature Photos (photo1 to photo5)
        ('media_1791629709177.jpg', [
            os.path.join(static_img_dir, 'photo1-music-stage'),
            os.path.join(media_gallery_dir, 'photo1-music-stage'),
            os.path.join(static_img_dir, 'live-music-stage'),
            os.path.join(media_gallery_dir, 'live-music-stage')
        ]),
        ('media_1791629726983.jpg', [
            os.path.join(static_img_dir, 'photo2-garden-walkway'),
            os.path.join(media_gallery_dir, 'photo2-garden-walkway'),
            os.path.join(static_img_dir, 'garden-evening-pathway'),
            os.path.join(media_gallery_dir, 'garden-evening-pathway')
        ]),
        ('media_1791629731081.jpg', [
            os.path.join(static_img_dir, 'photo3-restaurant-interior'),
            os.path.join(media_gallery_dir, 'photo3-restaurant-interior'),
            os.path.join(static_img_dir, 'indoor-lounge-hall'),
            os.path.join(media_gallery_dir, 'indoor-lounge-hall')
        ]),
        ('media_1791629735568.jpg', [
            os.path.join(static_img_dir, 'photo4-outdoor-lounge'),
            os.path.join(media_gallery_dir, 'photo4-outdoor-lounge'),
            os.path.join(static_img_dir, 'lounge-bar-seating'),
            os.path.join(media_gallery_dir, 'lounge-bar-seating')
        ]),
        ('media_1791629739379.jpg', [
            os.path.join(static_img_dir, 'photo5-restaurant-wide-ambience'),
            os.path.join(media_gallery_dir, 'photo5-restaurant-wide-ambience'),
            os.path.join(static_img_dir, 'starry-night-gazebo'),
            os.path.join(media_gallery_dir, 'starry-night-gazebo')
        ]),

        # Additional Grounds & Dining Photos
        ('media_1791628106920.jpg', [
            os.path.join(static_img_dir, 'resort-bar-counter'),
            os.path.join(media_gallery_dir, 'resort-bar-counter')
        ]),
        ('media_1791628107374.jpg', [
            os.path.join(static_img_dir, 'timur-restaurant-hall'),
            os.path.join(media_gallery_dir, 'timur-restaurant-hall')
        ]),
        ('media_1791628107618.jpg', [
            os.path.join(static_img_dir, 'garden-archway-path'),
            os.path.join(media_gallery_dir, 'garden-archway-path')
        ]),
        ('media_1791628107854.jpg', [
            os.path.join(static_img_dir, 'nature-walkway-canopy'),
            os.path.join(media_gallery_dir, 'nature-walkway-canopy')
        ]),
        ('media_1791628107885.jpg', [
            os.path.join(static_img_dir, 'resort-garden-entrance'),
            os.path.join(media_gallery_dir, 'resort-garden-entrance')
        ]),
    ]

    for src_name, out_list in tasks:
        in_p = os.path.join(src_dir, src_name)
        if os.path.exists(in_p):
            process_soft_natural_photo(in_p, out_list)
        else:
            print(f"Skipping missing: {src_name}")

    print("\nAll resort photos processed with soft, natural, pleasant lighting!")

if __name__ == '__main__':
    main()
