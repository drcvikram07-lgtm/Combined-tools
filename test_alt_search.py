"""
Test additional academic/medical image sources
"""
import requests
import urllib.parse
import json

def test_openi(query="periodontitis"):
    """NIH Open-i medical image search"""
    print(f"\n{'='*60}")
    print(f"NIH OPEN-I: '{query}'")
    print(f"{'='*60}")
    
    url = "https://openi.nlm.nih.gov/api/search"
    params = {
        'query': query,
        'it': 'x,p,g',  # image types: x-ray, photo, graphic
        'n': 20,
        'format': 'json',
    }
    headers = {
        'User-Agent': 'DentalPresentationTool/1.0 (academic research)',
    }
    
    try:
        res = requests.get(url, params=params, headers=headers, timeout=15)
        print(f"Status: {res.status_code}")
        
        if res.status_code == 200:
            data = res.json()
            total = data.get('total', 0)
            results = data.get('list', [])
            print(f"Total available: {total}")
            print(f"Results returned: {len(results)}")
            
            for i, r in enumerate(results[:10]):
                title = r.get('title', 'No title')
                img_large = r.get('imgLarge', '')
                img_thumb = r.get('imgThumb', '')
                detail_url = r.get('detailedQueryURL', '')
                safe = title.encode('ascii', 'replace').decode()[:70]
                print(f"  [{i}] {safe}")
                print(f"       LARGE: {img_large}")
                print(f"       THUMB: {img_thumb}")
        else:
            print(f"Error: {res.text[:300]}")
    except Exception as e:
        print(f"Exception: {e}")


def test_pubmed_images(query="ameloblastoma"):
    """PubMed Central image search via API"""
    print(f"\n{'='*60}")
    print(f"PUBMED CENTRAL: '{query}'")
    print(f"{'='*60}")
    
    url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"
    params = {
        'db': 'pmc',
        'term': f'{query} AND has_supplementary_data[filter]',
        'retmax': 10,
        'retmode': 'json',
    }
    headers = {
        'User-Agent': 'DentalPresentationTool/1.0',
    }
    
    try:
        res = requests.get(url, params=params, headers=headers, timeout=10)
        print(f"Status: {res.status_code}")
        if res.status_code == 200:
            data = res.json()
            id_list = data.get('esearchresult', {}).get('idlist', [])
            total = data.get('esearchresult', {}).get('count', 0)
            print(f"Total articles: {total}")
            print(f"IDs returned: {len(id_list)}")
            print(f"Sample IDs: {id_list[:5]}")
    except Exception as e:
        print(f"Exception: {e}")


def test_wikimedia_enhanced(query="ameloblastoma", count=20):
    """Enhanced Wikimedia search with better result quality"""
    print(f"\n{'='*60}")
    print(f"WIKIMEDIA ENHANCED: '{query}'")
    print(f"{'='*60}")
    
    url = "https://commons.wikimedia.org/w/api.php"
    params = {
        'action': 'query',
        'format': 'json',
        'generator': 'search',
        'gsrsearch': f'{query} filetype:bitmap',
        'gsrnamespace': '6',
        'gsrlimit': str(count),
        'prop': 'imageinfo',
        'iiprop': 'url|size|mime|extmetadata',
        'iiurlwidth': '300',
    }
    headers = {
        'User-Agent': 'DentalPresentationTool/1.0 (academic research tool)',
    }
    
    res = requests.get(url, params=params, headers=headers, timeout=10)
    print(f"Status: {res.status_code}")
    
    if res.status_code == 200:
        data = res.json()
        pages = data.get('query', {}).get('pages', {})
        
        results = []
        for pid, page in pages.items():
            imageinfo = page.get('imageinfo', [{}])[0]
            mime = imageinfo.get('mime', '')
            
            # Skip non-image files (PDFs, videos, etc)
            if not mime.startswith('image/'):
                continue
            
            murl = imageinfo.get('url', '')
            turl = imageinfo.get('thumburl', '') or murl
            title = page.get('title', 'Unknown').replace('File:', '')
            
            extmeta = imageinfo.get('extmetadata', {})
            desc = extmeta.get('ImageDescription', {}).get('value', '')
            import re
            desc = re.sub(r'<[^>]+>', '', desc)[:120] if desc else title
            
            if murl:
                results.append({
                    'murl': murl,
                    'turl': turl,
                    'title': desc or title,
                    'purl': imageinfo.get('descriptionurl', ''),
                    'mime': mime,
                })
        
        print(f"Image results (excluding PDFs/videos): {len(results)}")
        for i, r in enumerate(results[:15]):
            safe = r['title'].encode('ascii', 'replace').decode()[:70]
            print(f"  [{i}] [{r['mime']}] {safe}")
            print(f"       {r['turl'][:100]}")
        return results
    return []


if __name__ == "__main__":
    # Test Open-i (NIH medical image database)
    test_openi("periodontitis")
    test_openi("ameloblastoma radiograph")
    test_openi("dental implant")
    
    # Test Wikimedia enhanced (images only)
    test_wikimedia_enhanced("ameloblastoma")
    test_wikimedia_enhanced("periodontitis")
    test_wikimedia_enhanced("dental caries")
