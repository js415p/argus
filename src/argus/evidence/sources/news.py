"""News API collector for evidence collection."""

import uuid
from typing import Optional

import httpx

from argus.config import settings
from argus.logger import get_logger
from argus.models.evidence import EvidenceItem, EvidenceMetadata, Source, SourceType

logger = get_logger(__name__)


class NewsCollector:
    """NewsAPI.org collector for news articles."""

    BASE_URL = "https://newsapi.org/v2"

    def __init__(self):
        """Initialize the News collector."""
        self.api_key = settings.news_api_key

    async def search(self, query: str, max_results: int = 5) -> list[EvidenceItem]:
        """Search news articles related to the query."""
        if not self.api_key:
            logger.warning("News API key not configured")
            return []

        try:
            async with httpx.AsyncClient() as client:
                params = {
                    "q": query,
                    "apiKey": self.api_key,
                    "language": "en",
                    "sortBy": "relevancy",
                    "pageSize": max_results,
                }

                response = await client.get(f"{self.BASE_URL}/everything", params=params, timeout=10.0)
                response.raise_for_status()
                data = response.json()

                evidence_list = []
                for article in data.get("articles", []):
                    evidence = EvidenceItem(
                        id=str(uuid.uuid4()),
                        goal_id="",
                        source=Source(
                            id=f"news_{hash(article.get('url', '')) % 10000:04d}",
                            type=SourceType.NEWS,
                            name=article.get("source", {}).get("name", "News"),
                            url=article.get("url"),
                            credibility=0.7,
                        ),
                        content=(
                            f"Title: {article.get('title', '')}\n"
                            f"Source: {article.get('source', {}).get('name', '')}\n"
                            f"Description: {article.get('description', '')}\n"
                            f"Content: {article.get('content', '')[:500]}"
                        ),
                        metadata=EvidenceMetadata(
                            author=article.get("author"),
                            publication_date=article.get("publishedAt"),
                            tags=[query],
                        ),
                        confidence=0.7,
                    )
                    evidence_list.append(evidence)

                return evidence_list

        except Exception as e:
            logger.warning(f"Error collecting from News API: {e}")
            return []
