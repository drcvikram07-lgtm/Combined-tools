import requests
import re
import urllib.parse
q = "dental prosthetics"
url = f"https://html.duckduckgo.com/html/?q={urllib.parse.quote(q)}+image"
res = requests.get(url, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'})
# duckduckgo html version doesn't support image search directly well without js, it gives web results. 
# let's try google
google_url = f"https://www.google.com/search?tbm=isch&q={urllib.parse.quote(q)}"
res = requests.get(google_url, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'})
matches = re.findall(r'<img[^>]+src=["\'](https://encrypted-tbn0\.gstatic\.com/images[^"\']+)["\']', res.text)
print(f"Desktop UA: Found {len(matches)} images")
if not matches:
    res2 = requests.get(google_url, headers={'User-Agent': 'Mozilla/5.0'})
    matches2 = re.findall(r'<img[^>]+src=["\'](https://encrypted-[^"\']+)["\']', res2.text)
    print(f"Basic UA: Found {len(matches2)} images")
    if matches2: print(matches2[:3])
