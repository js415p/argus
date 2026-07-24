"""Tavily search collector for evidence collection."""

import uuid
from typing import Optional

from argus.config import settings
from argus.logger import get_logger
from argus.models.evidence import EvidenceItem, EvidenceMetadata, Source, SourceType

logger = get_logger(__name__)


class TavilyCollector:
    """Web search collector using Tavily API."""

    def __init__(self):
        """Initialize the Tavily collector."""
        self.api_key = settings.tavily_api_key

    def search(self, query: str, max_results: int = 5) -> list[EvidenceItem]:
        """Search using Tavily and return evidence items."""
        if not self.api_key:
            logger.warning("Tavily API key not configured")
            return []

        try:
            from tavily import TavilyClient

            client = TavilyClient(api_key=self.api_key)
            response = client.search(query=query, max_results=max_results)

            evidence_list = []
            for result in response.get("results", []):
                evidence = EvidenceItem(
                    id=str(uuid.uuid4()),
                    goal_id="",
                    source=Source(
                        id=f"tavily_{hash(result.get('url', '')) % 10000:04d}",
                        type=SourceType.WEB,
                        name=result.get("title", "Web Result"),
                        url=result.get("url"),
                        credibility=0.6,
                    ),
                    content=result.get("content", ""),
                    metadata=EvidenceMetadata(
                        author=result.get("author"),
                        tags=[query],
                    ),
                    confidence=0.6,
                )
                evidence_list.append(evidence)

            return evidence_list

        except Exception as e:
            logger.warning(f"Error collecting from Tavily: {e}")
            return []
