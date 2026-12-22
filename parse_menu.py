import re
import html
import json

src_file = r'C:\Users\maste\.gemini\antigravity-ide\brain\5fe2bdd7-5528-4d25-9bd8-a745c02350bc\.system_generated\steps\417\content.md'
with open(src_file, 'r', encoding='utf-8') as f:
    text = f.read()

sections = re.findall(r'<section\s+id=[\'"]([^\'"]+)[\'"][^>]*>(.*?)</section>', text, re.DOTALL)

categories = []
for sec_id, sec_content in sections:
    h2_match = re.search(r'<h2[^>]*>(.*?)</h2>', sec_content)
    cat_name = html.unescape(h2_match.group(1).strip()) if h2_match else sec_id.replace('-', ' ').title()
    
    lis = re.findall(r'<li[^>]*>(.*?)</li>', sec_content, re.DOTALL)
    items = []
    for li in lis:
        # extract item name
        name_match = re.search(r'<span\s+class=[\'"][^\'"]*text-\[0\.98rem\][^\'"]*[\'"][^>]*>(.*?)</span>', li)
        if not name_match:
            # fallback
            spans = re.findall(r'<span[^>]*>(.*?)</span>', li)
            name = spans[0] if spans else ''
        else:
            name = name_match.group(1)
        name = html.unescape(re.sub(r'<[^>]+>', '', name)).strip()
        
        # extract price
        price_match = re.search(r'NPR\s*</span>\s*([0-9\.,/]+)', li)
        price_str = price_match.group(1).strip() if price_match else ''
        
        if name:
            items.append({
                'name': name,
                'price_str': price_str
            })
            
    categories.append({
        'id': sec_id,
        'category': cat_name,
        'count': len(items),
        'items': items
    })

print(f"Extracted {len(categories)} categories:")
for c in categories:
    print(f" - {c['category']} ({c['id']}) : {c['count']} items")

with open('extracted_menu.json', 'w', encoding='utf-8') as f:
    json.dump(categories, f, indent=2, ensure_ascii=False)
