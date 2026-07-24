"""Knowledge gap detection for research."""

from argus.logger import get_logger

logger = get_logger(__name__)


class KnowledgeGapDetector:
    """Detector for knowledge gaps in research."""

    def detect_gaps(self, goal_description: str, evidence_list: list[dict],
                    source_types: list[str]) -> list[dict]:
        """Detect gaps in collected evidence."""
        gaps: list[dict] = []

        if not evidence_list:
            gaps.append({
                "type": "no_evidence",
                "description": "No evidence collected yet",
                "suggestion": "Begin evidence collection",
            })
            return gaps

        if len(evidence_list) < 5:
            gaps.append({
                "type": "insufficient_evidence",
                "description": f"Only {len(evidence_list)} pieces of evidence collected",
                "suggestion": "Collect more evidence for higher confidence",
            })

        expected_sources = {"web", "academic", "government"}
        collected_sources = set(source_types)
        missing_sources = expected_sources - collected_sources

        if missing_sources:
            gaps.append({
                "type": "missing_source_types",
                "description": f"Missing evidence from: {', '.join(missing_sources)}",
                "suggestion": f"Collect evidence from {', '.join(missing_sources)} sources",
            })

        goal_words = set(goal_description.lower().split())
        all_content = " ".join([ev.get("content", "") for ev in evidence_list])
        content_words = set(all_content.lower().split())

        coverage = len(goal_words.intersection(content_words)) / len(goal_words) if goal_words else 0
        if coverage < 0.3:
            gaps.append({
                "type": "low_coverage",
                "description": "Evidence does not cover key aspects of the goal",
                "suggestion": "Search for more specific information",
            })

        return gaps

    def suggest_additional_research(self, gaps: list[dict]) -> list[str]:
        """Suggest additional research based on gaps."""
        suggestions: list[str] = []

        for gap in gaps:
            if gap.get("suggestion"):
                suggestions.append(gap["suggestion"])

        return list(set(suggestions))
