import requests
import re
import html
import json

def test():
    # Append academic / clinical keywords to force clinical results
    raw_query = "pedodontics"
    clinical_query = f"{raw_query} dental clinical"
    
    url = f"https://www.bing.com/images/search?q={requests.utils.quote(clinical_query)}"
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
    }
    res = requests.get(url, headers=headers, timeout=10)
    
    all_iusc = list(re.finditer(r'class="iusc"', res.text))
    
    results = []
    for match in all_iusc[:25]:
        start = match.start()
        tag_start = res.text.rfind('<', 0, start)
        tag_end = res.text.find('>', start)
        tag = res.text[tag_start:tag_end+1]
        
        m_match = re.search(r'\sm="([^"]+)"', tag)
        if not m_match:
            m_match = re.search(r"\sm='([^']+)'", tag)
            
        if m_match:
            try:
                m_val = html.unescape(m_match.group(1))
                m_data = json.loads(m_val)
                murl = m_data.get('murl')
                purl = m_data.get('purl')
                title = m_data.get('title') or m_data.get('desc') or "Dental Image"
                title = title.replace('\ue000', '').replace('\ue001', '')
                
                results.append({
                    'murl': murl,
                    'purl': purl,
                    'title': title
                })
            except Exception:
                continue
                
    with open("bing_pedodontics_relevance.txt", "w", encoding="utf-8") as f:
        f.write(f"Raw Query: {raw_query}\n")
        f.write(f"Search Query: {clinical_query}\n")
        f.write(f"Total iusc elements: {len(all_iusc)}\n")
        f.write(f"Parsed: {len(results)}\n\n")
        for idx, r in enumerate(results):
            f.write(f"[{idx+1}] Title: {r['title']}\n")
            f.write(f"    Page: {r['purl']}\n")
            f.write(f"    Image: {r['murl']}\n\n")
            
    print("Saved Bing pedodontics results to bing_pedodontics_relevance.txt")

if __name__ == '__main__':
    test()
