import re

with open('google_scrape_test.html', 'r', encoding='utf-8') as f:
    text = f.read()

# Check title
title = re.search(r'<title>(.*?)</title>', text)
print('Title:', title.group(1) if title else 'NO TITLE')

# Check for consent
if 'consent' in text.lower():
    print('CONSENT PAGE DETECTED')
if 'captcha' in text.lower():
    print('CAPTCHA DETECTED')
if 'data-src' in text:
    print('data-src attributes found')

# Try base64 images
b64 = re.findall(r'data:image/[^;]+;base64,[A-Za-z0-9+/=]{20,}', text)
print(f'Base64 images: {len(b64)}')

# Try data-ou attributes
data_ou = re.findall(r'data-ou="([^"]+)"', text)
print(f'data-ou URLs: {len(data_ou)}')

# Try imgurl
imgurl = re.findall(r'imgurl=([^&"]+)', text)
print(f'imgurl params: {len(imgurl)}')

# Check for noscript
if '<noscript>' in text:
    print('NOSCRIPT detected - JS-heavy page')

# Print HTML snippet
print(f'\nHTML first 800 chars:')
print(text[:800])

# Check for any http image links at all
all_http = re.findall(r'https?://[^\s"<>]+\.(?:jpg|jpeg|png|gif|webp)', text)
print(f'\nAll http image links: {len(all_http)}')
for i, u in enumerate(all_http[:5]):
    print(f'  [{i}]: {u[:120]}')
