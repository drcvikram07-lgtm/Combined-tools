import urllib.request
import re

url = "https://www.google.com/search?tbm=isch&q=dental+prosthetics"
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)'})
try:
    res = urllib.request.urlopen(req).read().decode('utf-8', errors='ignore')
    urls = re.findall(r'<img[^>]+src=["\'](https://encrypted[^"\']+)["\']', res)
    if not urls:
        urls = re.findall(r'src=["\'](https://encrypted-[^"\']+)["\']', res)
    print(f"Found {len(urls)} images")
    if urls:
        print(urls[:3])
except Exception as e:
    print(f"Error: {e}")
