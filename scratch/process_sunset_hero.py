from PIL import Image, ImageEnhance
import os

source_file = r'C:\Users\maste\.gemini\antigravity-ide\brain\5fe2bdd7-5528-4d25-9bd8-a745c02350bc\.user_uploaded\media_1791632384325.jpg'
img = Image.open(source_file)

# 1. Generate 4K Desktop Master (3840 x 2160)
img_4k = img.resize((3840, 2160), Image.Resampling.LANCZOS)
enh_sharp = ImageEnhance.Sharpness(img_4k).enhance(1.2)
enh_contrast = ImageEnhance.Contrast(enh_sharp).enhance(1.05)

# 2. Generate 2K / Tablet Optimized (2048 x 1152)
img_2k = img.resize((2048, 1152), Image.Resampling.LANCZOS)

# 3. Generate Mobile Portrait Master (1080 x 1920) focused on the lit archway center
w, h = img.size
# Center crop for portrait phone screens (9:16 aspect ratio)
target_portrait_ratio = 9 / 16
portrait_w = int(h * target_portrait_ratio)
offset_x = (w - portrait_w) // 2
mobile_crop = img.crop((offset_x, 0, offset_x + portrait_w, h))
img_mobile = mobile_crop.resize((1080, 1920), Image.Resampling.LANCZOS)

# Save Master Assets
img_4k.save('static/images/hero-archway-sunset-4k.webp', 'WEBP', quality=92, method=6)
img_4k.save('static/images/hero-archway-sunset-4k.jpg', 'JPEG', quality=95, optimize=True)

img_mobile.save('static/images/hero-archway-sunset-mobile.webp', 'WEBP', quality=92, method=6)
img_mobile.save('static/images/hero-archway-sunset-mobile.jpg', 'JPEG', quality=95, optimize=True)

print("Saved all 4K responsive sunset archway hero assets!")
