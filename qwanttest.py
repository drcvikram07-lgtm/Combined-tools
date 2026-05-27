import requests

def test_qwant(query):
    url = "https://api.qwant.com/v3/search/images"
    
    params = {
        'count': 10,
        'q': query,
        't': 'images',
        'safesearch': 1,
        'locale': 'en_US',
        'offset': 0,
        'device': 'desktop'
    }
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
    }
    
    try:
        res = requests.get(url, params=params, headers=headers, timeout=10)
        print("Response status:", res.status_code)
        
        if res.status_code == 200:
            data = res.json()
            items = data.get('data', {}).get('result', {}).get('items', [])
            print(f"Found {len(items)} items.")
            
            for idx, item in enumerate(items[:5]):
                print(f"[{idx+1}] Title: {item.get('title')}")
                print(f"    Media (Full): {item.get('media')}")
                print(f"    Thumb: {item.get('thumbnail')}")
                print(f"    Page Link: {item.get('url')}")
        else:
            print("Response text:", res.text[:200])
    except Exception as e:
        print("Error:", e)

if __name__ == '__main__':
    test_qwant("ameloblastoma histology")
