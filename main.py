import requests
from bs4 import BeautifulSoup

# List of URLs to scrape
urls = [
    "https://superstreams07.blogspot.com/p/soccer-2.html",
    "https://www.stream2watch.ws/",
    "https://www.livetv.ru/en/",
    "https://cricfree.sc/",
    "https://firstrowsports.eu/",
    "https://sportsbay.org/",
    "https://footybitetv.com/",
    "https://streamwoop.com/"
]

# Function to scrape .m3u8 links from a given URL
def scrape_m3u8_links(url):
    try:
        response = requests.get(url)
        response.raise_for_status()
        soup = BeautifulSoup(response.content, 'html.parser')
        links = soup.find_all('a', href=True)
        m3u8_links = [link['href'] for link in links if link['href'].endswith('.m3u8')]
        return m3u8_links
    except requests.RequestException as e:
        print(f"Error scraping {url}: {e}")
        return []

# Scrape links from all URLs
all_m3u8_links = []
for url in urls:
    links = scrape_m3u8_links(url)
    if links:
        all_m3u8_links.extend(links)
        print(f"Found {len(links)} .m3u8 links on {url}")

# Print all collected .m3u8 links
for link in all_m3u8_links:
    print(link)
