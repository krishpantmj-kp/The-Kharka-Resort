import urllib.request
import re
import json

req = urllib.request.Request('https://kharka-menu-elegance.lovable.app/', headers={'User-Agent': 'Mozilla/5.0'})
try:
    html = urllib.request.urlopen(req).read().decode('utf-8')
    scripts = re.findall(r'<script[^>]*src="([^"]+)"', html)
    print("Scripts:", scripts)
    for s in scripts:
        if s.startswith('/'):
            js_url = 'https://kharka-menu-elegance.lovable.app' + s
        else:
            js_url = s
        try:
            js_content = urllib.request.urlopen(urllib.request.Request(js_url, headers={'User-Agent': 'Mozilla/5.0'})).read().decode('utf-8')
            images = re.findall(r'https?://[^\s"\'<>]+\.(?:png|jpg|jpeg|webp)', js_content, re.IGNORECASE)
            assets = re.findall(r'["\'](/assets/[^"\']+)["\']', js_content)
            print(f"Found in {s}: {len(images)} full urls, {len(assets)} relative assets")
            if images:
                print("Images:", images[:10])
            if assets:
                print("Assets:", assets[:10])
        except Exception as e:
            print("Error reading JS:", e)
except Exception as e:
    print("Error:", e)
