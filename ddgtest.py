import requests
import re
import urllib.parse
import json

def test_ddg_images(query):
    # Step 1: Fetch VQD token
    search_url = f"https://duckduckgo.com/?q={urllib.parse.quote(query)}"
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
    }
    
    try:
        r = requests.get(search_url, headers=headers, timeout=10)
        print("VQD fetch status:", r.status_code)
        
        # Search for vqd token in the response
        vqd_match = re.search(r'vqd=([\d-]+)', r.text)
        if not vqd_match:
            vqd_match = re.search(r'vqd=["\']([\d-]+)["\']', r.text)
            
        if not vqd_match:
            print("Could not find VQD token!")
            # Save HTML for debugging
            with open("ddg_vqd_fail.html", "w", encoding="utf-8") as f:
                f.write(r.text)
            return
            
        vqd = vqd_match.group(1)
        print("Found VQD token:", vqd)
        
        # Step 2: Query the image API
        # The query endpoint is: https://duckduckgo.com/d.js
        # Or: https://duckduckgo.com/i.js
        image_url = "https://duckduckgo.com/i.js"
        params = {
            'l': 'us-en',
            'o': 'json',
            'q': query,
            'vqd': vqd,
            'f': ',,,',
            'p': '1'
        }
        
        headers['Accept'] = 'application/json'
        res = requests.get(image_url, params=params, headers=headers, timeout=10)
        print("Image query status:", res.status_code)
        
        if res.status_code == 200:
            data = res.json()
            results = data.get('results', [])
            print(f"Found {len(results)} images.")
            
            for idx, r in enumerate(results[:5]):
                print(f"[{idx+1}] Title: {r.get('title')}")
                print(f"    Source (murl): {r.get('image')}")
                print(f"    Thumb (turl): {r.get('thumbnail')}")
                print(f"    Page Link (purl): {r.get('url')}")
        else:
            print("Response text:", res.text[:200])
            
    except Exception as e:
        print("Error:", e)

if __name__ == '__main__':
    test_ddg_images("ameloblastoma histology")
