# Web Scraper
Production-grade web scraping toolkit.

Features:
- Robust HTML parsing with BeautifulSoup
- Error handling and retries
- CSS selector support
- Link extraction

Usage:
```python
scraper = WebScraper("https://example.com")
soup = scraper.fetch("https://example.com")
links = scraper.extract_links(soup)
```

Install:
```bash
pip install -r requirements.txt
```
