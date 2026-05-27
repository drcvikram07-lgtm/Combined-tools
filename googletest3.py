import requests
import re
import urllib.parse
import json

def test_google_ajax(query):
    # This URL targets the internal AJAX image query endpoint that loads infinite scroll chunks
    url = f"https://www.google.com/search?q={urllib.parse.quote(query)}&tbm=isch&asearch=ichunk&async=_id:rg_s,_pms:s,_fmt:pc"
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Accept': '*/*',
        'Referer': 'https://www.google.com/'
    }
    
    r = requests.get(url, headers=headers, timeout=10)
    print("Response status:", r.status_code)
    print("Response length:", len(r.text))
    
    # Save the response for analysis
    with open("google_ajax_response.txt", "w", encoding="utf-8") as f:
        f.write(r.text)
        
    print("Saved response to google_ajax_response.txt")
    
    # Google's desktop infinite scroll chunks contain elements like:
    # <div class="rg_meta notranslate">{"ou":"http://...", "oh":..., "tu":"http://...", "th":..., ...}</div>
    # Or in newer DOM layouts, they contain elements like:
    # <div data-ri="..." ...> <a href="..." ...> <img data-src="..." ...>
    # Let's count potential matches
    print("Count of rg_meta:", r.text.count("rg_meta"))
    print("Count of data-src:", r.text.count("data-src"))
    print("Count of gstatic:", r.text.count("gstatic.com"))
    
    # Let's see if we can extract image URLs using regex
    # Pattern 1: rg_meta JSON blocks
    meta_matches = re.findall(r'<div[^>]*class="rg_meta[^"]*"[^>]*>(.*?)</div>', r.text)
    print(f"Pattern 1 (rg_meta) found: {len(meta_matches)}")
    
    # Pattern 2: data-src and raw href links on newer Google DOM
    # Usually it's in a grid: a div with data-ri, containing an a tag and img tag
    # Let's try matching the image blocks
    # Each image result is represented as a block containing image URL and thumbnail
    # In newer layouts, Google uses json data in script tags, or structured attributes
    # Let's see if we can find any image URLs starting with http
    http_links = re.findall(r'"(https?://[^"]+?\.(?:jpg|png|jpeg))"', r.text, re.IGNORECASE)
    print(f"Found {len(http_links)} direct image URLs")
    for link in http_links[:5]:
        print("  Direct Link:", link)
        
    # Let's see if there are any base64 thumbnails or gstatic links
    gstatic_links = re.findall(r'"(https://encrypted-tbn0\.gstatic\.com/images\?q=[^"]+)"', r.text)
    print(f"Found {len(gstatic_links)} gstatic links")

if __name__ == '__main__':
    test_google_ajax("ameloblastoma histology")
