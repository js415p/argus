"""Evidence evaluator for Argus."""

from typing import Protocol

from argus.logger import get_logger
from argus.models.evidence import EvidenceItem, EvaluatedEvidence, SourceType
from argus.models.report import EvaluationResult

logger = get_logger(__name__)


class EvidenceEvaluator(Protocol):
    """Protocol for evidence evaluation."""

    def evaluate(self, evidence_list: list[dict], goal_description: str) -> EvaluationResult:
        """Evaluate a list of evidence."""
        ...

    def calculate_credibility(self, evidence: EvidenceItem) -> float:
        """Calculate credibility score for evidence."""
        ...

    def detect_conflicts(self, evidence_list: list[EvidenceItem]) -> list[dict]:
        """Detect conflicts between evidence."""
        ...


class EvidenceEvaluatorImpl:
    """Implementation of evidence evaluation."""

    CREDIBILITY_WEIGHTS = {
        SourceType.GOVERNMENT: 1.0,
        SourceType.ACADEMIC: 0.9,
        SourceType.INDUSTRY: 0.8,
        SourceType.DOCUMENT: 0.8,
        SourceType.EXPERT: 0.7,
        SourceType.NEWS: 0.6,
        SourceType.WEB: 0.5,
        SourceType.COMMUNITY: 0.4,
    }

    def evaluate(self, evidence_list: list[dict], goal_description: str) -> EvaluationResult:
        """Evaluate a list of evidence."""
        logger.info(f"Evaluating {len(evidence_list)} pieces of evidence")

        evaluated: list[dict] = []
        total_credibility = 0.0
        source_types: set[str] = set()

        for ev_dict in evidence_list:
            evidence = EvidenceItem(**ev_dict)
            credibility = self.calculate_credibility(evidence)
            relevance = self._calculate_relevance(evidence, goal_description)
            freshness = self._calculate_freshness(evidence)

            overall = (credibility * 0.5 + relevance * 0.3 + freshness * 0.2)

            evaluated_ev = EvaluatedEvidence(
                evidence=evidence,
                credibility_score=credibility,
                relevance_score=relevance,
                freshness_score=freshness,
                overall_score=overall,
            )
            evaluated.append(evaluated_ev.model_dump())
            total_credibility += credibility
            source_types.add(evidence.source.type.value)

        avg_credibility = total_credibility / len(evidence_list) if evidence_list else 0

        if avg_credibility >= 0.7:
            confidence_level = "high"
        elif avg_credibility >= 0.5:
            confidence_level = "medium"
        else:
            confidence_level = "low"

        return EvaluationResult(
            evaluated_evidence=evaluated,
            average_credibility=avg_credibility,
            source_diversity=len(source_types),
            confidence_level=confidence_level,
        )

    def calculate_credibility(self, evidence: EvidenceItem) -> float:
        """Calculate credibility score for evidence."""
        base_weight = self.CREDIBILITY_WEIGHTS.get(evidence.source.type, 0.5)
        source_credibility = evidence.source.credibility

        return (base_weight * 0.6 + source_credibility * 0.4)

    def _calculate_relevance(self, evidence: EvidenceItem, goal_description: str) -> float:
        """Calculate relevance score based on content overlap."""
        goal_words = set(goal_description.lower().split())
        content_words = set(evidence.content.lower().split())

        if not goal_words:
            return 0.5

        overlap = len(goal_words.intersection(content_words))
        return min(overlap / len(goal_words), 1.0)

    def _calculate_freshness(self, evidence: EvidenceItem) -> float:
        """Calculate freshness score."""
        return 0.7

    def detect_conflicts(self, evidence_list: list[EvidenceItem]) -> list[dict]:
        """Detect conflicts between evidence."""
        conflicts: list[dict] = []

        if len(evidence_list) < 2:
            return conflicts

        for i, ev1 in enumerate(evidence_list):
            for ev2 in evidence_list[i + 1:]:
                if ev1.source.type != ev2.source.type:
                    if self._has_potential_conflict(ev1, ev2):
                        conflicts.append({
                            "evidence_ids": [ev1.id, ev2.id],
                            "topic": "Conflicting information",
                            "description": f"Different perspectives from {ev1.source.type} and {ev2.source.type}",
                        })

        return conflicts

    def _has_potential_conflict(self, ev1: EvidenceItem, ev2: EvidenceItem) -> bool:
        """Check if two evidence items might conflict."""
        return True
