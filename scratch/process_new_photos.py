from PIL import Image, ImageEnhance
import os

images_map = {
    'C:\\Users\\maste\\.gemini\\antigravity-ide\\brain\\5fe2bdd7-5528-4d25-9bd8-a745c02350bc\\.user_uploaded\\media_1791633167715.jpg': {
        'name': 'resort-front-cottage-entrance',
        'contrast': 1.10,
        'sharpness': 1.30,
        'color': 1.12
    },
    'C:\\Users\\maste\\.gemini\\antigravity-ide\\brain\\5fe2bdd7-5528-4d25-9bd8-a745c02350bc\\.user_uploaded\\media_1791633167660.jpg': {
        'name': 'resort-garden-canopy-suite',
        'contrast': 1.10,
        'sharpness': 1.30,
        'color': 1.15
    },
    'C:\\Users\\maste\\.gemini\\antigravity-ide\\brain\\5fe2bdd7-5528-4d25-9bd8-a745c02350bc\\.user_uploaded\\media_1791633167613.jpg': {
        'name': 'resort-covered-gazebo-patio',
        'contrast': 1.12,
        'sharpness': 1.30,
        'color': 1.15
    },
    'C:\\Users\\maste\\.gemini\\antigravity-ide\\brain\\5fe2bdd7-5528-4d25-9bd8-a745c02350bc\\.user_uploaded\\media_1791633167638.jpg': {
        'name': 'resort-brick-cottage-exterior',
        'contrast': 1.10,
        'sharpness': 1.30,
        'color': 1.15
    },
    'C:\\Users\\maste\\.gemini\\antigravity-ide\\brain\\5fe2bdd7-5528-4d25-9bd8-a745c02350bc\\.user_uploaded\\media_1791633167686.jpg': {
        'name': 'resort-vintage-bicycle-garden',
        'contrast': 1.10,
        'sharpness': 1.30,
        'color': 1.12
    }
}

for src_path, config in images_map.items():
    img = Image.open(src_path)
    enh_c = ImageEnhance.Contrast(img).enhance(config['contrast'])
    enh_col = ImageEnhance.Color(enh_c).enhance(config['color'])
    enh_s = ImageEnhance.Sharpness(enh_col).enhance(config['sharpness'])
    
    jpg_path = f"static/images/{config['name']}.jpg"
    webp_path = f"static/images/{config['name']}.webp"
    
    enh_s.save(jpg_path, 'JPEG', quality=95, optimize=True)
    enh_s.save(webp_path, 'WEBP', quality=92, method=6)
    print(f"Exported: {jpg_path} and {webp_path}")

print("All 5 new authentic photos processed successfully!")
