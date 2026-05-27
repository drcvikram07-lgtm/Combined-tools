from icrawler.builtin import BingImageCrawler
import glob

# Test fetching one image
bing_crawler = BingImageCrawler(storage={'root_dir': 'test_bing_images'}, feeder_threads=1, parser_threads=1, downloader_threads=1)
bing_crawler.crawl(keyword='dental prosthetics', max_num=1)

images = glob.glob('test_bing_images/*')
print(f"Icrawler (Bing) downloaded {len(images)} images")
