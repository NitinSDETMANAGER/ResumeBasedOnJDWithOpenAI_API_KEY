import requests
from bs4 import BeautifulSoup
from utils.logger import setup_logger

logger = setup_logger(__name__)

class ScraperService:
    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }

    def fetch_job_description(self, url: str) -> str:
        """
        Fetches and extracts text content from a job posting URL.
        """
        try:
            logger.info(f"Fetching job description from: {url}")
            response = requests.get(url, headers=self.headers, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Remove script and style elements
            for script in soup(["script", "style", "nav", "footer", "header"]):
                script.decompose()
                
            # Get text
            text = soup.get_text(separator=' ')
            
            # Clean text
            lines = (line.strip() for line in text.splitlines())
            chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
            text = '\n'.join(chunk for chunk in chunks if chunk)
            
            # Limit length to avoid token limits if necessary (basic check)
            if len(text) > 10000:
                logger.warning("Job description is very long, truncating to first 10000 chars.")
                text = text[:10000]
                
            return text
            
        except requests.RequestException as e:
            logger.error(f"Failed to fetch URL {url}: {e}")
            raise
        except Exception as e:
            logger.error(f"Error parsing job description: {e}")
            raise
