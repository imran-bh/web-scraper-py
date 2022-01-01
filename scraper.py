import requests
from bs4 import BeautifulSoup
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class WebScraper:
    def __init__(self, base_url):
        self.base_url = base_url
        self.session = requests.Session()
    
    def fetch(self, url):
        """Fetch and parse HTML"""
        try:
            response = self.session.get(url, timeout=10)
            response.raise_for_status()
            return BeautifulSoup(response.content, 'html.parser')
        except requests.RequestException as e:
            logger.error(f"Error fetching {url}: {e}")
            return None
    
    def extract_links(self, soup):
        """Extract all links from page"""
        if not soup:
            return []
        links = []
        for link in soup.find_all('a', href=True):
            links.append(link['href'])
        return links
    
    def extract_text(self, soup, selector):
        """Extract text by CSS selector"""
        if not soup:
            return []
        elements = soup.select(selector)
        return [elem.get_text(strip=True) for elem in elements]

if __name__ == "__main__":
    scraper = WebScraper("https://example.com")
    soup = scraper.fetch("https://example.com")
    links = scraper.extract_links(soup)
    print(f"Found {len(links)} links")
