"""Semantic Scholar API collector for academic papers."""

import uuid
from typing import Optional

import httpx

from argus.config import settings
from argus.logger import get_logger
from argus.models.evidence import EvidenceItem, EvidenceMetadata, Source, SourceType

logger = get_logger(__name__)


class AcademicCollector:
    """Semantic Scholar API collector for academic papers."""

    BASE_URL = "https://api.semanticscholar.org/graph/v1"

    def __init__(self):
        """Initialize the Academic collector."""
        self.api_key = settings.semantic_scholar_api_key

    async def search(self, query: str, max_results: int = 5) -> list[EvidenceItem]:
        """Search academic papers related to the query."""
        try:
            async with httpx.AsyncClient() as client:
                params = {
                    "query": query,
                    "limit": max_results,
                    "fields": "title,abstract,authors,year,citationCount,url,externalIds",
                }

                headers = {}
                if self.api_key:
                    headers["x-api-key"] = self.api_key

                response = await client.get(
                    f"{self.BASE_URL}/paper/search",
                    params=params,
                    headers=headers,
                    timeout=10.0,
                )
                response.raise_for_status()
                data = response.json()

                evidence_list = []
                for paper in data.get("data", []):
                    authors = ", ".join([a.get("name", "") for a in paper.get("authors", [])[:3]])

                    evidence = EvidenceItem(
                        id=str(uuid.uuid4()),
                        goal_id="",
                        source=Source(
                            id=f"academic_{paper.get('paperId', '')}",
                            type=SourceType.ACADEMIC,
                            name="Semantic Scholar",
                            url=paper.get("url"),
                            credibility=0.85,
                        ),
                        content=(
                            f"Title: {paper.get('title', '')}\n"
                            f"Authors: {authors}\n"
                            f"Year: {paper.get('year', '')}\n"
                            f"Citations: {paper.get('citationCount', 0)}\n"
                            f"Abstract: {paper.get('abstract', '')}"
                        ),
                        metadata=EvidenceMetadata(
                            author=authors,
                            publication_date=str(paper.get("year", "")),
                            tags=[query],
                        ),
                        confidence=0.85,
                    )
                    evidence_list.append(evidence)

                return evidence_list

        except Exception as e:
            logger.warning(f"Error collecting from Semantic Scholar: {e}")
            return []
