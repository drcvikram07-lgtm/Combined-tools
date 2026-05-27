from icrawler.builtin import GoogleImageCrawler
import os
import glob

# Test fetching one image
google_crawler = GoogleImageCrawler(storage={'root_dir': 'test_images'}, feeder_threads=1, parser_threads=1, downloader_threads=1)
google_crawler.crawl(keyword='dental prosthetics', max_num=1)

images = glob.glob('test_images/*')
print(f"Icrawler downloaded {len(images)} images")
