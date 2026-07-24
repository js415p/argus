"""Goal processor for Argus."""

from typing import Protocol

from argus.errors import AmbiguousGoalError
from argus.logger import get_logger
from argus.models.goal import GoalInput, GoalOutput, GoalStatus

logger = get_logger(__name__)


class GoalProcessor(Protocol):
    """Protocol for goal processing."""

    def process(self, input: GoalInput) -> GoalOutput:
        """Process a goal input."""
        ...

    def is_ambiguous(self, goal: GoalInput) -> bool:
        """Check if a goal is ambiguous."""
        ...

    def generate_clarification(self, goal: GoalInput) -> list[str]:
        """Generate clarification questions for an ambiguous goal."""
        ...


class GoalProcessorImpl:
    """Implementation of goal processing."""

    def process(self, input: GoalInput) -> GoalOutput:
        """Process a goal input."""
        logger.info(f"Processing goal: {input.title}")

        if self.is_ambiguous(input):
            questions = self.generate_clarification(input)
            return GoalOutput(
                goal_id="",
                status=GoalStatus.CLARIFYING,
                clarification_questions=questions,
            )

        goal_id = f"goal_{hash(input.title) % 10000:04d}"
        return GoalOutput(
            goal_id=goal_id,
            status=GoalStatus.ACTIVE,
        )

    def is_ambiguous(self, goal: GoalInput) -> bool:
        """Check if a goal is ambiguous."""
        ambiguous_keywords = ["대해", "관해서", "について", "뭐", "어떤", "조사해줘", "알아봐"]
        title_lower = goal.title.lower()

        ambiguous_count = sum(1 for kw in ambiguous_keywords if kw in title_lower)
        if ambiguous_count >= 2:
            return True

        if len(goal.title) < 15:
            return True

        return False

    def generate_clarification(self, goal: GoalInput) -> list[str]:
        """Generate clarification questions for an ambiguous goal."""
        questions = []

        if len(goal.title) < 15:
            questions.append("연구 주제를 더 구체적으로 설명해주세요.")

        if "什么时候" in goal.title or "언제" in goal.title:
            questions.append("특정 시간 범위가 있나요? (예:最近 1년, 5년 등)")

        if "어떤" in goal.title or "무엇" in goal.title:
            questions.append("어떤 관점에서 조사하면 좋을까요? (예: 기술, 경제, 법적 측면 등)")

        if not questions:
            questions.append("목표가 조금 모호합니다. 더 구체적인 조사 범위를 알려주세요.")

        return questions
