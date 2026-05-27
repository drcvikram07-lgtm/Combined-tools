import re

def test_extract():
    # Read the saved mobile response
    try:
        with open("google_mobile_response.html", "r", encoding="utf-8") as f:
            text = f.read()
    except FileNotFoundError:
        print("google_mobile_response.html not found.")
        return
        
    print("File size:", len(text))
    
    # 1. Search for any strings starting with https://encrypted-tbn
    tbn_matches = re.findall(r'(https://encrypted-tbn[^"\',\s\\]+)', text)
    print(f"Found {len(tbn_matches)} tbn matches")
    for t in tbn_matches[:5]:
        print("  Tbn Match:", t)
        
    # 2. Search for any script tags and count them
    scripts = re.findall(r'<script[^>]*>(.*?)</script>', text, re.DOTALL)
    print(f"Found {len(scripts)} script tags")
    
    # Let's inspect scripts containing gstatic or http
    has_links = 0
    for idx, s in enumerate(scripts):
        if "gstatic" in s or "http" in s:
            has_links += 1
            if has_links <= 3:
                print(f"\nScript [{idx+1}] length: {len(s)}")
                print(s[:500])

if __name__ == '__main__':
    test_extract()
