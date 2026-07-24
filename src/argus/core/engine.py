"""Main engine for Argus research intelligence system."""

from argus.core.goal import GoalProcessorImpl
from argus.core.planner import ResearchPlannerImpl
from argus.database import init_db, save_evidence, save_goal, save_report
from argus.evidence.collector import EvidenceCollectorImpl
from argus.evidence.evaluator import EvidenceEvaluatorImpl
from argus.logger import get_logger
from argus.models.goal import GoalInput, GoalStatus
from argus.report.generator import ReportGeneratorImpl

logger = get_logger(__name__)


class ArgusEngine:
    """Main research intelligence engine."""

    def __init__(self):
        """Initialize the engine."""
        self.goal_processor = GoalProcessorImpl()
        self.planner = ResearchPlannerImpl()
        self.collector = EvidenceCollectorImpl()
        self.evaluator = EvidenceEvaluatorImpl()
        self.report_generator = ReportGeneratorImpl()
        init_db()

    def run(self, goal_input: GoalInput) -> dict:
        """Run the full research pipeline."""
        logger.info(f"Starting research for: {goal_input.title}")

        goal_output = self.goal_processor.process(goal_input)

        if goal_output.status == GoalStatus.CLARIFYING:
            return {
                "status": "clarifying",
                "questions": goal_output.clarification_questions,
            }

        save_goal(
            goal_id=goal_output.goal_id,
            title=goal_input.title,
            description=goal_input.description,
            status=goal_output.status.value,
            constraints=goal_input.constraints,
            preferences=goal_input.preferences.model_dump(),
        )

        plan = self.planner.create_plan(
            goal_id=goal_output.goal_id,
            goal_description=goal_input.description,
            constraints=goal_input.constraints,
            preferences=goal_input.preferences.model_dump(),
        )

        collection = self.collector.collect(
            goal_id=goal_output.goal_id,
            search_queries=plan.search_queries,
            target_sources=plan.target_sources,
        )

        for ev in collection.evidence_list:
            save_evidence(
                evidence_id=ev.get("id", ""),
                goal_id=goal_output.goal_id,
                source_id=ev.get("source", {}).get("id", ""),
                content=ev.get("content", ""),
                confidence=ev.get("confidence", 0.5),
            )

        evaluation = self.evaluator.evaluate(
            evidence_list=collection.evidence_list,
            goal_description=goal_input.description,
        )

        report = self.report_generator.generate(
            goal_id=goal_output.goal_id,
            goal_description=goal_input.description,
            evidence_list=collection.evidence_list,
            conflicts=[],
            confidence_level=evaluation.confidence_level,
        )

        save_report(
            report_id=report.id,
            goal_id=goal_output.goal_id,
            title=report.title,
            summary=report.summary,
            conclusion=report.conclusion,
            confidence_score=report.confidence_score,
        )

        return {
            "status": "completed",
            "goal_id": goal_output.goal_id,
            "report": report.model_dump(),
        }
