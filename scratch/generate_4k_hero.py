from PIL import Image, ImageEnhance, ImageFilter

orig = Image.open('static/images/garden-archway-path.jpg')
w, h = orig.size

# Clean crop: remove the scooter at the bottom right corner cleanly
# The scooter is in bottom-right corner below h*0.85 and x > w*0.85
# So let's crop bottom 10% and right 5%
clean_img = orig.crop((0, 0, int(w * 0.94), int(h * 0.90)))

target_w = 3840
target_h = 2160

cw, ch = clean_img.size
target_ratio = target_w / target_h
current_ratio = cw / ch

if current_ratio > target_ratio:
    new_cw = int(ch * target_ratio)
    offset = (cw - new_cw) // 2
    clean_img = clean_img.crop((offset, 0, offset + new_cw, ch))
else:
    new_ch = int(cw / target_ratio)
    offset = (ch - new_ch) // 2
    clean_img = clean_img.crop((0, offset, cw, offset + new_ch))

# Upscale in 2 stages with subtle unsharp mask for 4K crispness
step1 = clean_img.resize((int(target_w * 0.6), int(target_h * 0.6)), Image.Resampling.LANCZOS)
step2 = step1.resize((target_w, target_h), Image.Resampling.LANCZOS)

# Subtle warmth and vibrant resort grading
enh_contrast = ImageEnhance.Contrast(step2)
img_4k = enh_contrast.enhance(1.08)

enh_color = ImageEnhance.Color(img_4k)
img_4k = enh_color.enhance(1.18)

enh_sharp = ImageEnhance.Sharpness(img_4k)
img_4k = enh_sharp.enhance(1.3)

# Save
img_4k.save('static/images/hero-garden-archway-4k.jpg', 'JPEG', quality=95, optimize=True)
img_4k.save('static/images/hero-garden-archway-4k.webp', 'WEBP', quality=92, method=6)
print("Finished clean 4k export!")
