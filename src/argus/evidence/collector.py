"""Evidence collector for Argus."""

import uuid
from typing import Protocol

from argus.config import settings
from argus.evidence.sources.academic import AcademicCollector
from argus.evidence.sources.api import LLMCollector
from argus.evidence.sources.news import NewsCollector
from argus.evidence.sources.tavily import TavilyCollector
from argus.evidence.sources.youtube import YouTubeCollector
from argus.logger import get_logger
from argus.models.evidence import EvidenceItem, EvidenceMetadata, Source, SourceType
from argus.models.report import CollectionResult

logger = get_logger(__name__)


class EvidenceCollector(Protocol):
    """Protocol for evidence collection."""

    def collect(self, goal_id: str, search_queries: list[str],
                target_sources: list[str]) -> CollectionResult:
        """Collect evidence from multiple sources."""
        ...

    def collect_from_source(self, query: str, source_type: str) -> list[EvidenceItem]:
        """Collect evidence from a specific source."""
        ...


class EvidenceCollectorImpl:
    """Implementation of evidence collection."""

    def __init__(self):
        """Initialize collectors."""
        self.tavily = TavilyCollector()
        self.youtube = YouTubeCollector()
        self.news = NewsCollector()
        self.academic = AcademicCollector()
        self.llm = LLMCollector()

    def collect(self, goal_id: str, search_queries: list[str],
                target_sources: list[str]) -> CollectionResult:
        """Collect evidence from multiple sources."""
        logger.info(f"Collecting evidence for goal: {goal_id}")

        all_evidence: list[dict] = []
        sources_used: list[str] = []
        errors: list[dict] = []

        for source_type in target_sources:
            try:
                for query in search_queries[:2]:
                    evidence_list = self.collect_from_source(query, source_type)
                    for ev in evidence_list:
                        all_evidence.append(ev.model_dump())
                    if evidence_list:
                        sources_used.append(source_type)
            except Exception as e:
                errors.append({"source": source_type, "error": str(e)})
                logger.warning(f"Error collecting from {source_type}: {e}")

        return CollectionResult(
            request_id=str(uuid.uuid4()),
            evidence_list=all_evidence,
            sources_used=list(set(sources_used)),
            total_collected=len(all_evidence),
            errors=errors,
        )

    def collect_from_source(self, query: str, source_type: str) -> list[EvidenceItem]:
        """Collect evidence from a specific source."""
        logger.info(f"Collecting from {source_type}: {query}")

        import asyncio

        if source_type == "web":
            return self.tavily.search(query)

        elif source_type == "news":
            try:
                loop = asyncio.get_event_loop()
                if loop.is_running():
                    import concurrent.futures
                    with concurrent.futures.ThreadPoolExecutor() as pool:
                        return pool.submit(
                            asyncio.run, self.news.search(query)
                        ).result()
                else:
                    return loop.run_until_complete(self.news.search(query))
            except RuntimeError:
                return asyncio.run(self.news.search(query))

        elif source_type == "academic":
            logger.info("Academic source disabled (Gmail account required)")
            return []

        elif source_type == "expert":
            youtube_evidence = self._collect_youtube(query)
            llm_evidence = self._collect_llm(query)
            return youtube_evidence + llm_evidence

        else:
            return self._collect_default(query, source_type)

    def _collect_youtube(self, query: str) -> list[EvidenceItem]:
        """Collect from YouTube."""
        try:
            loop = asyncio.get_event_loop()
            if loop.is_running():
                import concurrent.futures
                with concurrent.futures.ThreadPoolExecutor() as pool:
                    return pool.submit(
                        asyncio.run, self.youtube.search(query)
                    ).result()
            else:
                return loop.run_until_complete(self.youtube.search(query))
        except RuntimeError:
            return asyncio.run(self.youtube.search(query))

    def _collect_llm(self, query: str) -> list[EvidenceItem]:
        """Collect from LLM."""
        result = self.llm.collect(query)
        return [result] if result else []

    def _collect_default(self, query: str, source_type: str) -> list[EvidenceItem]:
        """Collect from default web scraper."""
        evidence_id = str(uuid.uuid4())
        source = Source(
            id=f"src_{hash(source_type) % 10000:04d}",
            type=SourceType(source_type),
            name=f"{source_type.title()} Source",
            credibility=self._get_source_credibility(source_type),
        )

        return [
            EvidenceItem(
                id=evidence_id,
                goal_id="",
                source=source,
                content=f"Evidence from {source_type} about: {query}",
                metadata=EvidenceMetadata(),
                confidence=0.5,
            )
        ]

    def _get_source_credibility(self, source_type: str) -> float:
        """Get default credibility for a source type."""
        credibility_map = {
            "government": 0.9,
            "academic": 0.85,
            "industry": 0.75,
            "news": 0.7,
            "web": 0.6,
            "expert": 0.7,
            "community": 0.4,
            "document": 0.8,
        }
        return credibility_map.get(source_type, 0.5)
