import urllib.request
import re

url = 'https://kharka-menu-elegance.lovable.app/assets/index-DwMoqomd.js'
js = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})).read().decode('utf-8')

# Find any image imports or assets or base64 or paths
for m in re.finditer(r'["\']([^"\']+\.(?:png|jpg|jpeg|webp|svg))["\']', js, re.IGNORECASE):
    print("Match:", m.group(1))

# Check for Lovable media / supabase / unsplash / s3
for m in re.finditer(r'https?://[^\s"\'`]+\.(?:png|jpg|jpeg|webp)', js, re.IGNORECASE):
    print("URL match:", m.group(0))

# Search for hero background or banner image references
for m in re.finditer(r'(?:hero|banner|background|bg|header)[^;{}]{0,100}', js, re.IGNORECASE):
    print("Keyword context:", m.group(0))
