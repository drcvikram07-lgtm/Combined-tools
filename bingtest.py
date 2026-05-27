import requests
import re
import urllib.parse

def fetch_bing_image(query):
    try:
        url = f"https://www.bing.com/images/search?q={urllib.parse.quote(query)}"
        res = requests.get(url, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'})
        if res.status_code == 200:
            urls = re.findall(r'murl&quot;:&quot;(http[^&]+)&quot;', res.text)
            if urls:
                return [u for u in urls if u.endswith('.jpg') or u.endswith('.png')]
    except Exception as e:
        print(f"Error: {e}")
    return []

if __name__ == '__main__':
    images = fetch_bing_image('dental prosthetics')
    print(f"Bing images found: {len(images)}")
    if images:
        print(images[:3])
