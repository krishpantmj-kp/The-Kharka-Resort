from PIL import Image, ImageEnhance

# 1. Process and enhance Photo 2 (Garden Walkway) into an ultra crisp landscape asset
img2 = Image.open('static/images/photo2-garden-walkway.jpg')
# Crop slightly to perfect 4:3 or 16:10 frame
w2, h2 = img2.size
# Crop bottom watermark if any and top slightly for optimal landscape focus
img2_crop = img2.crop((0, 0, w2, int(h2 * 0.96)))
enh_c2 = ImageEnhance.Contrast(img2_crop).enhance(1.08)
enh_col2 = ImageEnhance.Color(enh_c2).enhance(1.15)
enh_s2 = ImageEnhance.Sharpness(enh_col2).enhance(1.25)
enh_s2.save('static/images/photo2-garden-walkway.jpg', 'JPEG', quality=95, optimize=True)
enh_s2.save('static/images/photo2-garden-walkway.webp', 'WEBP', quality=92, method=6)

# 2. Process Photo 3 (Restaurant interior) into an ultra crisp wide/landscape asset
img3 = Image.open('static/images/photo3-restaurant-interior.jpg')
w3, h3 = img3.size
img3_crop = img3.crop((0, 0, w3, int(h3 * 0.96)))
enh_c3 = ImageEnhance.Contrast(img3_crop).enhance(1.08)
enh_col3 = ImageEnhance.Color(enh_c3).enhance(1.15)
enh_s3 = ImageEnhance.Sharpness(enh_col3).enhance(1.25)
enh_s3.save('static/images/photo3-restaurant-interior.jpg', 'JPEG', quality=95, optimize=True)
enh_s3.save('static/images/photo3-restaurant-interior.webp', 'WEBP', quality=92, method=6)

print("Optimized photo2 and photo3 assets successfully!")
