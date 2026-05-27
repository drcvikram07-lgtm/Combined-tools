import requests
import re
import urllib.parse
import html

def test_opera():
    query = "ameloblastoma histology"
    url = f"https://www.google.com/search?q={urllib.parse.quote(query)}&tbm=isch"
    # Opera Mini User-Agent
    headers = {
        'User-Agent': 'Opera/9.80 (Android; Opera Mini/36.1.2254/119.132; U; en) Presto/2.12.423 Version/12.16'
    }
    
    r = requests.get(url, headers=headers, timeout=10)
    print("Response status:", r.status_code)
    print("Final URL:", r.url)
    print("Length:", len(r.text))
    
    with open("google_opera_response.html", "w", encoding="utf-8") as f:
        f.write(r.text)
        
    # Check if we got any images
    img_matches = re.findall(r'<img[^>]+src="([^"]+)"', r.text)
    print(f"Found {len(img_matches)} img tags")
    
    # Check for gstatic images (thumbnails)
    gstatic_matches = re.findall(r'src="(https://encrypted-tbn0\.gstatic\.com/images\?q=[^"]+)"', r.text)
    print(f"Found {len(gstatic_matches)} gstatic links")
    
    # Check for direct full-res images links (/imgres?imgurl=)
    imgres_matches = re.findall(r'imgurl=([^&]+)', r.text)
    print(f"Found {len(imgres_matches)} imgurl values")
    
    if img_matches:
        print("\nFirst 5 raw img src links:")
        for idx, src in enumerate(img_matches[:5]):
            print(f"  [{idx+1}] {src[:100]}")

if __name__ == '__main__':
    test_opera()
