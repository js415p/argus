"""Sources package for Argus."""

from argus.evidence.sources.academic import AcademicCollector
from argus.evidence.sources.api import LLMCollector
from argus.evidence.sources.news import NewsCollector
from argus.evidence.sources.registry import SourceRegistry
from argus.evidence.sources.tavily import TavilyCollector
from argus.evidence.sources.web import WebScraper
from argus.evidence.sources.youtube import YouTubeCollector

__all__ = [
    "AcademicCollector",
    "LLMCollector",
    "NewsCollector",
    "SourceRegistry",
    "TavilyCollector",
    "WebScraper",
    "YouTubeCollector",
]
