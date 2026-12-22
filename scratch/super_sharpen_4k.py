from PIL import Image, ImageEnhance, ImageFilter
import os

source_file = r'C:\Users\maste\.gemini\antigravity-ide\brain\5fe2bdd7-5528-4d25-9bd8-a745c02350bc\.user_uploaded\media_1791632384325.jpg'
orig = Image.open(source_file)

# 1. High Precision Multi-Stage Unsharp Mask & Micro-contrast Upscaling
# Stage 1: Initial bicubic/lanczos enlargement
w, h = orig.size
target_w, target_h = 3840, 2160

# First enhance details on source before scaling
enh_detail = orig.filter(ImageFilter.UnsharpMask(radius=1.5, percent=150, threshold=2))
enh_contrast = ImageEnhance.Contrast(enh_detail).enhance(1.08)
enh_color = ImageEnhance.Color(enh_contrast).enhance(1.12)

# Multi-step upscale to preserve edge crispness without blur
step1 = enh_color.resize((int(target_w * 0.65), int(target_h * 0.65)), Image.Resampling.LANCZOS)
step1 = step1.filter(ImageFilter.UnsharpMask(radius=1.2, percent=120, threshold=2))

step2 = step1.resize((target_w, target_h), Image.Resampling.LANCZOS)
step2 = step2.filter(ImageFilter.UnsharpMask(radius=1.0, percent=130, threshold=2))

# Final sharpness enhancement
enh_sharp = ImageEnhance.Sharpness(step2).enhance(1.4)

# Save Master 4K Ultra-Sharp Images (Max Quality 98%)
enh_sharp.save('static/images/hero-archway-sunset-4k.webp', 'WEBP', quality=96, method=6)
enh_sharp.save('static/images/hero-archway-sunset-4k.jpg', 'JPEG', quality=98, optimize=True)

# 2. Ultra-Sharp Mobile Portrait (1080 x 1920)
target_portrait_ratio = 9 / 16
portrait_w = int(h * target_portrait_ratio)
offset_x = (w - portrait_w) // 2
mobile_crop = orig.crop((offset_x, 0, offset_x + portrait_w, h))

mobile_detail = mobile_crop.filter(ImageFilter.UnsharpMask(radius=1.5, percent=140, threshold=2))
img_mobile = mobile_detail.resize((1080, 1920), Image.Resampling.LANCZOS)
img_mobile = img_mobile.filter(ImageFilter.UnsharpMask(radius=1.0, percent=130, threshold=2))
img_mobile = ImageEnhance.Sharpness(img_mobile).enhance(1.35)
img_mobile = ImageEnhance.Contrast(img_mobile).enhance(1.08)

img_mobile.save('static/images/hero-archway-sunset-mobile.webp', 'WEBP', quality=96, method=6)
img_mobile.save('static/images/hero-archway-sunset-mobile.jpg', 'JPEG', quality=98, optimize=True)

print("4K Ultra-Sharp processing complete!")
