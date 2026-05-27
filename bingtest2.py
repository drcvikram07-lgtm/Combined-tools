import requests
import re
import json

def search_bing_images(query, count=20):
    """Scrape Bing image search results."""
    url = f"https://www.bing.com/images/search?q={requests.utils.quote(query)}&form=HDRSC2&first=1"
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
    }
    res = requests.get(url, headers=headers, timeout=10)
    
    # Try multiple patterns
    # Pattern 1: murl (media URL) - full resolution
    murls = re.findall(r'murl&quot;:&quot;(https?://[^&]+?)&quot;', res.text)
    
    # Pattern 2: turl (thumbnail URL)  
    turls = re.findall(r'turl&quot;:&quot;(https?://[^&]+?)&quot;', res.text)
    
    # Pattern 3: data-src on img tags
    datasrcs = re.findall(r'data-src="(https?://[^"]+)"', res.text)
    
    # Pattern 4: src on img tags (thumbnails)
    srcs = re.findall(r'<img[^>]+class="mimg[^>]+src="(https?://[^"]+)"', res.text)
    
    print(f"murls: {len(murls)}")
    print(f"turls: {len(turls)}")
    print(f"datasrcs: {len(datasrcs)}")
    print(f"srcs: {len(srcs)}")
    
    if murls:
        print("\n--- Sample murls ---")
        for u in murls[:5]:
            print(u)
    if turls:
        print("\n--- Sample turls ---")
        for u in turls[:5]:
            print(u)
    if datasrcs:
        print("\n--- Sample datasrcs ---")
        for u in datasrcs[:5]:
            print(u)
    if srcs:
        print("\n--- Sample srcs ---")
        for u in srcs[:5]:
            print(u)

search_bing_images("dental prosthetics types")
