import urllib.request
import re

url = "https://images.google.com/images?q=dental+prosthetics"
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/4.0 (compatible; MSIE 6.0; Windows NT 5.1)'})
try:
    res = urllib.request.urlopen(req).read().decode('utf-8', errors='ignore')
    urls = re.findall(r'<img[^>]+src=["\'](https://[^"\']+)["\']', res)
    print(f"Found {len(urls)} images")
    if urls:
        print(urls[:3])
except Exception as e:
    print(f"Error: {e}")
