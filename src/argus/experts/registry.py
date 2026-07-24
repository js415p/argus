"""Expert registry for managing experts."""

from typing import Protocol

from argus.database import get_experts_by_field, save_expert, update_expert_scores
from argus.logger import get_logger
from argus.models.expert import Expert

logger = get_logger(__name__)


class ExpertRegistry(Protocol):
    """Protocol for expert registry."""

    def find_experts(self, field: str) -> list[Expert]:
        """Find experts in a field."""
        ...

    def update_expert_scores(self, expert_id: str, influence: float | None = None,
                             expertise_score: float | None = None) -> None:
        """Update expert scores."""
        ...

    def add_new_expert(self, expert: Expert) -> None:
        """Add a new expert to the registry."""
        ...


class ExpertRegistryImpl:
    """Implementation of expert registry."""

    def find_experts(self, field: str) -> list[Expert]:
        """Find experts in a field."""
        logger.info(f"Finding experts in field: {field}")

        experts_data = get_experts_by_field(field)

        experts = []
        for data in experts_data:
            expert = Expert(
                id=data["id"],
                name=data["name"],
                field=data["field"],
                affiliation=data.get("affiliation"),
                influence=data.get("influence", 0.5),
                citation_count=data.get("citation_count", 0),
                expertise_score=data.get("expertise_score", 0.5),
            )
            experts.append(expert)

        return experts

    def update_expert_scores(self, expert_id: str, influence: float | None = None,
                             expertise_score: float | None = None) -> None:
        """Update expert scores."""
        logger.info(f"Updating scores for expert: {expert_id}")
        update_expert_scores(expert_id, influence, expertise_score)

    def add_new_expert(self, expert: Expert) -> None:
        """Add a new expert to the registry."""
        logger.info(f"Adding new expert: {expert.name}")
        save_expert(
            expert_id=expert.id,
            name=expert.name,
            field=expert.field,
            affiliation=expert.affiliation,
            influence=expert.influence,
            citation_count=expert.citation_count,
            expertise_score=expert.expertise_score,
        )
