"""Web scraper for evidence collection."""

import uuid
from typing import Optional

import httpx
from bs4 import BeautifulSoup

from argus.logger import get_logger
from argus.models.evidence import EvidenceItem, EvidenceMetadata, Source, SourceType

logger = get_logger(__name__)


class WebScraper:
    """Web scraper for collecting evidence from websites."""

    def __init__(self):
        """Initialize the web scraper."""
        self.headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        }

    async def scrape(self, url: str, query: str) -> Optional[EvidenceItem]:
        """Scrape content from a URL."""
        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(url, headers=self.headers, timeout=10.0)
                response.raise_for_status()

                soup = BeautifulSoup(response.text, "html.parser")

                title = soup.find("title")
                title_text = title.text if title else "No title"

                paragraphs = soup.find_all("p")
                content = " ".join([p.text for p in paragraphs[:5]])

                if not content:
                    return None

                return EvidenceItem(
                    id=str(uuid.uuid4()),
                    goal_id="",
                    source=Source(
                        id=f"web_{hash(url) % 10000:04d}",
                        type=SourceType.WEB,
                        name=title_text,
                        url=url,
                        credibility=0.5,
                    ),
                    content=content[:1000],
                    metadata=EvidenceMetadata(
                        author=None,
                        tags=[query],
                    ),
                    confidence=0.5,
                )
        except Exception as e:
            logger.warning(f"Error scraping {url}: {e}")
            return None

    def search(self, query: str) -> list[str]:
        """Get search results URLs (simplified)."""
        return [
            f"https://example.com/search?q={query.replace(' ', '+')}",
        ]
