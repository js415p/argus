"""Report generator for Argus."""

import uuid
from typing import Protocol

from argus.logger import get_logger
from argus.models.report import ReportOutput

logger = get_logger(__name__)


class ReportGenerator(Protocol):
    """Protocol for report generation."""

    def generate(self, goal_id: str, goal_description: str,
                 evidence_list: list[dict], conflicts: list[dict],
                 confidence_level: str) -> ReportOutput:
        """Generate a research report."""
        ...

    def generate_summary(self, evidence_list: list[dict]) -> str:
        """Generate a summary from evidence."""
        ...

    def generate_conclusion(self, evidence_list: list[dict],
                            conflicts: list[dict], confidence: str) -> str:
        """Generate a conclusion from evidence and conflicts."""
        ...


class ReportGeneratorImpl:
    """Implementation of report generation."""

    def generate(self, goal_id: str, goal_description: str,
                 evidence_list: list[dict], conflicts: list[dict],
                 confidence_level: str) -> ReportOutput:
        """Generate a research report."""
        logger.info(f"Generating report for goal: {goal_id}")

        summary = self.generate_summary(evidence_list)
        conclusion = self.generate_conclusion(evidence_list, conflicts, confidence_level)

        confidence_score = {
            "high": 0.85,
            "medium": 0.65,
            "low": 0.45,
        }.get(confidence_level, 0.5)

        return ReportOutput(
            id=str(uuid.uuid4()),
            goal_id=goal_id,
            title=f"Research Report: {goal_description}",
            summary=summary,
            conclusion=conclusion,
            evidence_list=evidence_list,
            confidence_score=confidence_score,
            conflicts=[],
        )

    def generate_summary(self, evidence_list: list[dict]) -> str:
        """Generate a summary from evidence."""
        if not evidence_list:
            return "No evidence collected."

        source_types = set()
        for ev in evidence_list:
            if "source" in ev and "type" in ev["source"]:
                source_types.add(ev["source"]["type"])

        return (
            f"Collected {len(evidence_list)} pieces of evidence from "
            f"{len(source_types)} different source types."
        )

    def generate_conclusion(self, evidence_list: list[dict],
                            conflicts: list[dict], confidence: str) -> str:
        """Generate a conclusion from evidence and conflicts."""
        if not evidence_list:
            return "Insufficient evidence to draw a conclusion."

        conclusion = f"Based on {len(evidence_list)} pieces of evidence"

        if conflicts:
            conclusion += f", with {len(conflicts)} conflicts identified"
            conclusion += " that require further analysis"
        else:
            conclusion += " with consistent findings"

        conclusion += f". Confidence level: {confidence}."

        return conclusion
