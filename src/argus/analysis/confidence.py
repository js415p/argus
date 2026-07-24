"""Confidence assessment for evidence analysis."""

from argus.logger import get_logger
from argus.models.report import ConfidenceResult

logger = get_logger(__name__)


class ConfidenceAssessor:
    """Assessor for research confidence levels."""

    def __init__(self, min_threshold: float = 0.7):
        """Initialize the confidence assessor."""
        self.min_threshold = min_threshold

    def assess(self, evidence_count: int, source_diversity: int,
               average_credibility: float, conflicts_count: int,
               goal_complexity: str = "moderate") -> ConfidenceResult:
        """Assess overall confidence level."""
        logger.info(f"Assessing confidence: {evidence_count} evidence, {source_diversity} sources")

        evidence_score = min(evidence_count / 10, 1.0)
        diversity_score = min(source_diversity / 4, 1.0)
        conflict_penalty = conflicts_count * 0.1

        overall = (average_credibility * 0.4 + evidence_score * 0.3 + diversity_score * 0.3) - conflict_penalty
        overall = max(0.0, min(1.0, overall))

        if overall >= 0.7:
            confidence_level = "high"
        elif overall >= 0.5:
            confidence_level = "medium"
        else:
            confidence_level = "low"

        can_conclude = overall >= self.min_threshold

        recommendations = []
        if not can_conclude:
            if evidence_count < 5:
                recommendations.append("Collect more evidence")
            if source_diversity < 3:
                recommendations.append("Use more diverse sources")
            if conflicts_count > 0:
                recommendations.append("Resolve conflicts before concluding")
            if average_credibility < 0.5:
                recommendations.append("Find more credible sources")

        return ConfidenceResult(
            overall_confidence=overall,
            confidence_level=confidence_level,
            can_conclude=can_conclude,
            recommendations=recommendations,
        )

    def should_continue_research(self, confidence: float) -> bool:
        """Check if more research is needed."""
        return confidence < self.min_threshold
