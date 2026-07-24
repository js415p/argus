"""Research planner for Argus."""

from typing import Protocol

from argus.logger import get_logger
from argus.models.report import ResearchPlan

logger = get_logger(__name__)


class ResearchPlanner(Protocol):
    """Protocol for research planning."""

    def create_plan(self, goal_id: str, goal_description: str, 
                    constraints: list[str] | None = None, 
                    preferences: dict | None = None) -> ResearchPlan:
        """Create a research plan for a goal."""
        ...

    def generate_search_queries(self, goal: str) -> list[str]:
        """Generate search queries from a goal."""
        ...

    def select_sources(self, goal: str, preferences: dict | None = None) -> list[str]:
        """Select target sources for research."""
        ...


class ResearchPlannerImpl:
    """Implementation of research planning."""

    def create_plan(self, goal_id: str, goal_description: str,
                    constraints: list[str] | None = None,
                    preferences: dict | None = None) -> ResearchPlan:
        """Create a research plan for a goal."""
        logger.info(f"Creating research plan for goal: {goal_id}")

        search_queries = self.generate_search_queries(goal_description)
        target_sources = self.select_sources(goal_description, preferences)

        plan_id = f"plan_{hash(goal_id) % 10000:04d}"
        return ResearchPlan(
            id=plan_id,
            goal_id=goal_id,
            search_queries=search_queries,
            target_sources=target_sources,
            strategy=self._generate_strategy(goal_description, target_sources),
            estimated_duration=len(search_queries) * 2,
        )

    def generate_search_queries(self, goal: str) -> list[str]:
        """Generate search queries from a goal."""
        queries = [goal]

        keywords = goal.split()
        if len(keywords) > 3:
            queries.append(" ".join(keywords[:3]))
            queries.append(" ".join(keywords[-3:]))

        queries.append(f"{goal} 최신 동향")
        queries.append(f"{goal} 분석")

        return queries[:5]

    def select_sources(self, goal: str, preferences: dict | None = None) -> list[str]:
        """Select target sources for research."""
        default_sources = ["web", "government", "news", "expert"]

        if preferences:
            prefer = preferences.get("prefer_sources", [])
            exclude = preferences.get("exclude_sources", [])

            if prefer:
                return prefer
            if exclude:
                return [s for s in default_sources if s not in exclude]

        return default_sources

    def _generate_strategy(self, goal: str, sources: list[str]) -> str:
        """Generate a research strategy description."""
        return (
            f"Research strategy for: {goal}\n"
            f"Target sources: {', '.join(sources)}\n"
            f"Approach: Multi-source evidence collection with conflict detection"
        )
