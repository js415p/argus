"""Conflict detection for evidence analysis."""

from argus.logger import get_logger
from argus.models.evidence import EvidenceItem

logger = get_logger(__name__)


class ConflictDetector:
    """Detector for conflicts between evidence."""

    def detect(self, evidence_list: list[EvidenceItem]) -> list[dict]:
        """Detect conflicts between evidence items."""
        conflicts: list[dict] = []

        if len(evidence_list) < 2:
            return conflicts

        for i, ev1 in enumerate(evidence_list):
            for ev2 in evidence_list[i + 1:]:
                if self._has_conflict(ev1, ev2):
                    conflicts.append({
                        "evidence_ids": [ev1.id, ev2.id],
                        "topic": self._identify_topic(ev1, ev2),
                        "description": f"Conflicting information from {ev1.source.type} and {ev2.source.type}",
                    })

        return conflicts

    def _has_conflict(self, ev1: EvidenceItem, ev2: EvidenceItem) -> bool:
        """Check if two evidence items conflict."""
        if ev1.source.type == ev2.source.type:
            return False

        keywords1 = set(ev1.content.lower().split())
        keywords2 = set(ev2.content.lower().split())

        overlap = keywords1.intersection(keywords2)
        if len(overlap) < 3:
            return False

        negative_words = {"not", "no", "never", "false", "incorrect", "wrong", "contrary"}
        has_negative = any(w in overlap for w in negative_words)

        return has_negative or ev1.source.type != ev2.source.type

    def _identify_topic(self, ev1: EvidenceItem, ev2: EvidenceItem) -> str:
        """Identify the topic of conflict."""
        words1 = set(ev1.content.lower().split())
        words2 = set(ev2.content.lower().split())
        common = words1.intersection(words2)

        if common:
            return " ".join(list(common)[:5])
        return "General conflict"
