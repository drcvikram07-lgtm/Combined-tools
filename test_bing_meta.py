import requests
import re
import html
import json

def test():
    query = "dental implants"
    url = f"https://www.bing.com/images/search?q={requests.utils.quote(query)}"
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
    }
    res = requests.get(url, headers=headers, timeout=10)
    
    # Let's find all occurrences of class="iusc"
    all_iusc = list(re.finditer(r'class="iusc"', res.text))
    print(f"Total 'class=\"iusc\"' occurrences: {len(all_iusc)}")
    
    results = []
    for idx, match in enumerate(all_iusc):
        start = match.start()
        # Find the tag start <a and tag end >
        # Search backwards for <
        tag_start = res.text.rfind('<', 0, start)
        # Search forwards for >
        tag_end = res.text.find('>', start)
        
        tag = res.text[tag_start:tag_end+1]
        
        # Now extract the m attribute
        m_match = re.search(r'\sm="([^"]+)"', tag)
        if not m_match:
            m_match = re.search(r"\sm='([^']+)'", tag)
            
        if m_match:
            m_val = html.unescape(m_match.group(1))
            try:
                m_data = json.loads(m_val)
                murl = m_data.get('murl')
                purl = m_data.get('purl')
                title = m_data.get('title') or m_data.get('desc') or "Dental Image"
                
                # Let's find the img tag inside the anchor or right after it
                # Search forwards in res.text from tag_end
                img_chunk = res.text[tag_end:tag_end+2000]
                img_match = re.search(r'<img[^>]+src="([^"]+)"', img_chunk)
                turl = img_match.group(1) if img_match else None
                
                if not turl:
                    img_match = re.search(r'<img[^>]+data-src="([^"]+)"', img_chunk)
                    turl = img_match.group(1) if img_match else None
                    
                results.append({
                    'murl': murl,
                    'turl': turl or murl,
                    'title': title,
                    'purl': purl
                })
            except Exception as e:
                # print(f"Error parsing JSON: {e}")
                pass
                
    print(f"Successfully parsed: {len(results)}")
    for i, r in enumerate(results[:5]):
        print(f"[{i+1}] Title: {r['title'][:60]}")
        print(f"    Source URL: {r['murl']}")
        print(f"    Thumb URL: {r['turl']}")

if __name__ == '__main__':
    test()
