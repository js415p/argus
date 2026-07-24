"""Source registry for managing evidence sources."""

from argus.logger import get_logger
from argus.models.evidence import SourceType

logger = get_logger(__name__)


class SourceRegistry:
    """Registry for managing evidence source types."""

    def __init__(self):
        """Initialize the source registry."""
        self._sources: dict[str, dict] = {}
        self._initialize_defaults()

    def _initialize_defaults(self):
        """Initialize default source configurations."""
        defaults = {
            SourceType.WEB.value: {
                "name": "Web (Tavily)",
                "credibility": 0.6,
                "enabled": True,
                "requires_api": True,
            },
            SourceType.GOVERNMENT.value: {
                "name": "Government",
                "credibility": 0.9,
                "enabled": True,
                "requires_api": False,
            },
            SourceType.ACADEMIC.value: {
                "name": "Academic (Semantic Scholar)",
                "credibility": 0.85,
                "enabled": False,  # 비활성화: Gmail 계정 필요
                "requires_api": True,
            },
            SourceType.INDUSTRY.value: {
                "name": "Industry",
                "credibility": 0.75,
                "enabled": True,
                "requires_api": False,
            },
            SourceType.NEWS.value: {
                "name": "News (NewsAPI)",
                "credibility": 0.7,
                "enabled": True,
                "requires_api": True,
            },
            SourceType.EXPERT.value: {
                "name": "Expert (YouTube + Qwen)",
                "credibility": 0.7,
                "enabled": True,
                "requires_api": True,
            },
            SourceType.COMMUNITY.value: {
                "name": "Community",
                "credibility": 0.4,
                "enabled": True,
                "requires_api": False,
            },
            SourceType.DOCUMENT.value: {
                "name": "Document",
                "credibility": 0.8,
                "enabled": True,
                "requires_api": False,
            },
        }
        self._sources = defaults

    def get_source(self, source_type: str) -> dict | None:
        """Get source configuration by type."""
        return self._sources.get(source_type)

    def get_enabled_sources(self) -> list[str]:
        """Get list of enabled source types."""
        return [st for st, conf in self._sources.items() if conf.get("enabled", True)]

    def get_credibility(self, source_type: str) -> float:
        """Get credibility for a source type."""
        source = self._sources.get(source_type)
        return source.get("credibility", 0.5) if source else 0.5

    def get_api_sources(self) -> list[str]:
        """Get list of sources that require API keys."""
        return [st for st, conf in self._sources.items() if conf.get("requires_api", False)]
