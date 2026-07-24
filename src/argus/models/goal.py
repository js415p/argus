"""Goal model for Argus."""

from datetime import datetime
from enum import Enum
from typing import Optional

from pydantic import BaseModel, Field


class GoalStatus(str, Enum):
    """Status of a research goal."""

    PENDING = "pending"
    CLARIFYING = "clarifying"
    ACTIVE = "active"
    COMPLETED = "completed"


class Preferences(BaseModel):
    """User preferences for research."""

    prefer_sources: list[str] = Field(default_factory=list)
    exclude_sources: list[str] = Field(default_factory=list)
    prefer_experts: list[str] = Field(default_factory=list)
    exclude_experts: list[str] = Field(default_factory=list)


class GoalInput(BaseModel):
    """Input data for a research goal."""

    title: str = Field(..., min_length=5)
    description: str = Field(..., min_length=10)
    constraints: list[str] = Field(default_factory=list)
    preferences: Preferences = Field(default_factory=Preferences)


class GoalOutput(BaseModel):
    """Output from goal processing."""

    goal_id: str
    status: GoalStatus
    clarification_questions: list[str] = Field(default_factory=list)
    research_plan: Optional[dict] = None


class Goal(BaseModel):
    """Full goal entity with metadata."""

    id: str
    title: str
    description: str
    constraints: list[str] = Field(default_factory=list)
    preferences: Preferences = Field(default_factory=Preferences)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    status: GoalStatus = GoalStatus.PENDING
