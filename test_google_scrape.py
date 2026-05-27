import requests
import re
import html
import json
import sys

def test_google_scrape(query="dental implants"):
    url = f"https://www.google.com/search?q={requests.utils.quote(query)}&tbm=isch&ijn=0"
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
        'Accept-Language': 'en-US,en;q=0.5',
    }
    res = requests.get(url, headers=headers, timeout=10)
    print(f"Status: {res.status_code}")
    print(f"Response length: {len(res.text)}")
    
    # Method 1: Find high-res image URLs in script data
    # Google embeds full-res URLs in script blocks like ["url",width,height]
    img_pattern = r'\["(https?://[^"]+\.(?:jpg|jpeg|png|gif|webp))",\d+,\d+'
    img_urls = re.findall(img_pattern, res.text)
    print(f"\nMethod 1 - Direct image URLs: {len(img_urls)}")
    for i, u in enumerate(img_urls[:5]):
        safe = u.encode('ascii', 'replace').decode()
        print(f"  [{i}]: {safe[:120]}...")
    
    # Method 2: Find thumbnail URLs from encrypted-tbn0
    thumb_pattern = r'"(https://encrypted-tbn0\.gstatic\.com/images\?[^"]+)"'
    thumb_urls = re.findall(thumb_pattern, res.text)
    print(f"\nMethod 2 - Thumbnail URLs: {len(thumb_urls)}")
    for i, u in enumerate(thumb_urls[:5]):
        safe = u.encode('ascii', 'replace').decode()
        print(f"  [{i}]: {safe[:120]}...")
    
    # Method 3: Look for metadata blocks with image info
    # Google uses AF_initDataCallback with key 'ds:1' containing image data
    meta_pattern = r'"(https?://[^"]+)",[^,]*,"(https?://encrypted-tbn0[^"]+)"'
    meta_matches = re.findall(meta_pattern, res.text)
    print(f"\nMethod 3 - Metadata pairs (src+thumb): {len(meta_matches)}")
    for i, (src, thumb) in enumerate(meta_matches[:5]):
        safe_src = src.encode('ascii', 'replace').decode()
        print(f"  [{i}] SRC: {safe_src[:100]}")
    
    # Method 4: Parse from the rg_meta tags if present
    rg_meta = re.findall(r'class="rg_meta[^"]*"[^>]*>([^<]+)<', res.text)
    print(f"\nMethod 4 - rg_meta tags: {len(rg_meta)}")
    
    # Method 5: Extract from data-tbnid blocks  
    tbnid_blocks = re.findall(r'data-tbnid="([^"]+)"', res.text)
    print(f"\nMethod 5 - data-tbnid blocks: {len(tbnid_blocks)}")
    
    # Method 6: Look for the JSON data embedded in script tags
    script_blocks = re.findall(r'<script[^>]*>AF_initDataCallback\((.*?)\);</script>', res.text, re.DOTALL)
    print(f"\nMethod 6 - AF_initDataCallback scripts: {len(script_blocks)}")
    
    # Method 7: Try a different approach - find ALL URLs that look like images
    all_img_urls = re.findall(r'"(https?://[^"]{20,}\.(?:jpg|jpeg|png|gif|webp|svg)[^"]*)"', res.text)
    # Filter out google/gstatic internal URLs
    external_imgs = [u for u in all_img_urls if 'gstatic.com' not in u and 'google.com' not in u]
    print(f"\nMethod 7 - All external image URLs: {len(external_imgs)}")
    for i, u in enumerate(external_imgs[:5]):
        safe = u.encode('ascii', 'replace').decode()
        print(f"  [{i}]: {safe[:120]}...")
    
    # Save raw HTML for inspection
    with open('google_scrape_test.html', 'w', encoding='utf-8') as f:
        f.write(res.text)
    print(f"\nRaw HTML saved to google_scrape_test.html for inspection")

if __name__ == "__main__":
    test_google_scrape()
