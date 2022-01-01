import unittest
from scraper import WebScraper
from unittest.mock import patch, MagicMock

class TestWebScraper(unittest.TestCase):
    def setUp(self):
        self.scraper = WebScraper("https://example.com")
    
    @patch('requests.Session.get')
    def test_fetch_success(self, mock_get):
        mock_response = MagicMock()
        mock_response.content = b'<html><body>Test</body></html>'
        mock_get.return_value = mock_response
        
        result = self.scraper.fetch("https://example.com")
        self.assertIsNotNone(result)

if __name__ == '__main__':
    unittest.main()
