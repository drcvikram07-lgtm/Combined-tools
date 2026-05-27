import requests
import re
import urllib.parse

def test_mobile():
    query = "ameloblastoma histology"
    url = f"https://www.google.com/search?q={urllib.parse.quote(query)}&tbm=isch"
    # Modern Android Mobile User-Agent
    headers = {
        'User-Agent': 'Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Mobile Safari/537.36'
    }
    
    r = requests.get(url, headers=headers, timeout=10)
    print("Response status:", r.status_code)
    print("Final URL:", r.url)
    print("Length:", len(r.text))
    
    with open("google_mobile_response.html", "w", encoding="utf-8") as f:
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

if __name__ == '__main__':
    test_mobile()
