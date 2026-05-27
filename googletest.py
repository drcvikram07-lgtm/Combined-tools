import requests
from bs4 import BeautifulSoup
import re
import urllib.parse
query = "dental prosthetics"
url = f"https://www.google.com/search?q={urllib.parse.quote(query)}&tbm=isch"
headers = {'User-Agent': 'Mozilla/5.0'}
res = requests.get(url, headers=headers)
soup = BeautifulSoup(res.text, 'html.parser')
images = soup.find_all('img')
print(f"Total img tags: {len(images)}")
srcs = [img.get('src') for img in images if img.get('src') and img.get('src').startswith('http')]
print(f"Valid image URLs: {len(srcs)}")
for src in srcs[:5]:
    print(src)
