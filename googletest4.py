import re
import html

def analyze():
    with open("google_image_response.html", "r", encoding="utf-8") as f:
        text = f.read()
        
    print("HTML Length:", len(text))
    
    # Extract page title
    title = re.search(r'<title>(.*?)</title>', text, re.IGNORECASE)
    print("Title:", title.group(1) if title else "None")
    
    # Look for headings <h1>, <h2>, <h3>
    headings = re.findall(r'<h[1-6][^>]*>(.*?)</h[1-6]>', text, re.IGNORECASE)
    print("Headings:", [html.unescape(h) for h in headings])
    
    # Look for paragraphs <p>
    paragraphs = re.findall(r'<p[^>]*>(.*?)</p>', text, re.IGNORECASE)
    print("Paragraphs (first 10):", [html.unescape(p)[:100] for p in paragraphs[:10]])
    
    # Look for links
    links = re.findall(r'<a[^>]+href="([^"]+)"[^>]*>(.*?)</a>', text, re.IGNORECASE)
    print("Links (first 10):", [(l[0][:60], html.unescape(l[1])[:30]) for l in links[:10]])

if __name__ == '__main__':
    analyze()
