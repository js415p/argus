"""Report model for Argus."""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class Conflict(BaseModel):
    """A conflict between evidence."""

    id: str
    evidence_ids: list[str]
    topic: str
    description: str
    resolution: Optional[str] = None


class ResearchPlan(BaseModel):
    """Research plan for a goal."""

    id: str
    goal_id: str
    search_queries: list[str] = Field(default_factory=list)
    target_sources: list[str] = Field(default_factory=list)
    strategy: str = ""
    estimated_duration: int = 0  # minutes
    created_at: datetime = Field(default_factory=datetime.utcnow)


class ReportOutput(BaseModel):
    """Final research report."""

    id: str
    goal_id: str
    title: str
    summary: str
    conclusion: str
    evidence_list: list[dict] = Field(default_factory=list)
    confidence_score: float = Field(ge=0.0, le=1.0)
    conflicts: list[Conflict] = Field(default_factory=list)
    generated_at: datetime = Field(default_factory=datetime.utcnow)


class CollectionResult(BaseModel):
    """Result of evidence collection."""

    request_id: str
    evidence_list: list[dict] = Field(default_factory=list)
    sources_used: list[str] = Field(default_factory=list)
    total_collected: int = 0
    errors: list[dict] = Field(default_factory=list)


class EvaluationResult(BaseModel):
    """Result of evidence evaluation."""

    evaluated_evidence: list[dict] = Field(default_factory=list)
    average_credibility: float = 0.0
    source_diversity: int = 0
    confidence_level: str = "low"


class ConfidenceResult(BaseModel):
    """Result of confidence assessment."""

    overall_confidence: float = Field(ge=0.0, le=1.0)
    confidence_level: str
    can_conclude: bool
    recommendations: list[str] = Field(default_factory=list)
