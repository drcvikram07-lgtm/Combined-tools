import requests
import urllib.parse

def test_google_scrape(query):
    url = f"https://www.google.com/search?q={urllib.parse.quote(query)}&tbm=isch"
    headers = {
        'User-Agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 8_0 like Mac OS X) AppleWebKit/600.1.3 (KHTML, like Gecko) Version/8.0 Mobile/12A437 Safari/600.1.4'
    }
    
    r = requests.get(url, headers=headers, timeout=10)
    print("Response status:", r.status_code)
    print("Final URL:", r.url)
    
    # Save the HTML to a file so we can view it
    with open("google_image_response.html", "w", encoding="utf-8") as f:
        f.write(r.text)
        
    print("Saved response to google_image_response.html")
    
    # Print some stats
    print("Count of 'img':", r.text.count("<img"))
    print("Count of 'src':", r.text.count("src="))
    print("Count of 'gstatic':", r.text.count("gstatic.com"))
    print("Count of 'http':", r.text.count("http"))

if __name__ == '__main__':
    test_google_scrape("ameloblastoma histology")
