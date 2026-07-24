"""YouTube Data API collector for evidence collection."""

import uuid
from typing import Optional

import httpx

from argus.config import settings
from argus.logger import get_logger
from argus.models.evidence import EvidenceItem, EvidenceMetadata, Source, SourceType

logger = get_logger(__name__)


class YouTubeCollector:
    """YouTube Data API collector for expert analysis videos."""

    BASE_URL = "https://www.googleapis.com/youtube/v3"

    def __init__(self):
        """Initialize the YouTube collector."""
        self.api_key = settings.youtube_api_key

    async def search(self, query: str, max_results: int = 5) -> list[EvidenceItem]:
        """Search YouTube for videos related to the query."""
        if not self.api_key:
            logger.warning("YouTube API key not configured")
            return []

        try:
            async with httpx.AsyncClient() as client:
                params = {
                    "part": "snippet",
                    "q": query,
                    "type": "video",
                    "maxResults": max_results,
                    "key": self.api_key,
                    "order": "relevance",
                }

                response = await client.get(f"{self.BASE_URL}/search", params=params, timeout=10.0)
                response.raise_for_status()
                data = response.json()

                evidence_list = []
                for item in data.get("items", []):
                    snippet = item.get("snippet", {})
                    video_id = item.get("id", {}).get("videoId", "")

                    evidence = EvidenceItem(
                        id=str(uuid.uuid4()),
                        goal_id="",
                        source=Source(
                            id=f"youtube_{video_id}",
                            type=SourceType.EXPERT,
                            name=snippet.get("channelTitle", "YouTube"),
                            url=f"https://www.youtube.com/watch?v={video_id}",
                            credibility=0.65,
                        ),
                        content=(
                            f"Title: {snippet.get('title', '')}\n"
                            f"Channel: {snippet.get('channelTitle', '')}\n"
                            f"Description: {snippet.get('description', '')[:500]}"
                        ),
                        metadata=EvidenceMetadata(
                            author=snippet.get("channelTitle"),
                            publication_date=snippet.get("publishedAt"),
                            tags=[query],
                        ),
                        confidence=0.65,
                    )
                    evidence_list.append(evidence)

                return evidence_list

        except Exception as e:
            logger.warning(f"Error collecting from YouTube: {e}")
            return []
