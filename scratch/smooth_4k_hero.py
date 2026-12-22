from PIL import Image, ImageEnhance, ImageFilter

source_file = r'C:\Users\maste\.gemini\antigravity-ide\brain\5fe2bdd7-5528-4d25-9bd8-a745c02350bc\.user_uploaded\media_1791632384325.jpg'
orig = Image.open(source_file)

# We will produce an elegantly balanced, smooth, cinematic luxury grading:
# 1. Subtle exposure / brightness normalization (reduce raw glare)
enh_bright = ImageEnhance.Brightness(orig).enhance(0.92)

# 2. Rich color depth & smooth tone curve
enh_contrast = ImageEnhance.Contrast(enh_bright).enhance(1.04)
enh_color = ImageEnhance.Color(enh_contrast).enhance(1.06)

# 3. 4K Ultra-HD Crisp multi-scale resize
target_w, target_h = 3840, 2160
img_4k = enh_color.resize((target_w, target_h), Image.Resampling.LANCZOS)
# Gentle, smooth unsharp mask (smooth fine details without harsh noise)
img_4k = img_4k.filter(ImageFilter.UnsharpMask(radius=1.2, percent=95, threshold=3))

img_4k.save('static/images/hero-archway-sunset-4k.webp', 'WEBP', quality=95, method=6)
img_4k.save('static/images/hero-archway-sunset-4k.jpg', 'JPEG', quality=96, optimize=True)

# Mobile portrait
w, h = enh_color.size
target_portrait_ratio = 9 / 16
portrait_w = int(h * target_portrait_ratio)
offset_x = (w - portrait_w) // 2
mobile_crop = enh_color.crop((offset_x, 0, offset_x + portrait_w, h))

img_mobile = mobile_crop.resize((1080, 1920), Image.Resampling.LANCZOS)
img_mobile = img_mobile.filter(ImageFilter.UnsharpMask(radius=1.2, percent=95, threshold=3))

img_mobile.save('static/images/hero-archway-sunset-mobile.webp', 'WEBP', quality=95, method=6)
img_mobile.save('static/images/hero-archway-sunset-mobile.jpg', 'JPEG', quality=96, optimize=True)

print("Smooth 4K master exported successfully!")
