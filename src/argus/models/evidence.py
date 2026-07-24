"""Evidence model for Argus."""

from datetime import datetime
from enum import Enum
from typing import Optional

from pydantic import BaseModel, Field


class SourceType(str, Enum):
    """Types of evidence sources."""

    WEB = "web"
    GOVERNMENT = "government"
    ACADEMIC = "academic"
    INDUSTRY = "industry"
    EXPERT = "expert"
    COMMUNITY = "community"
    NEWS = "news"
    DOCUMENT = "document"


class Source(BaseModel):
    """Source of evidence."""

    id: str
    type: SourceType
    name: str
    url: Optional[str] = None
    credibility: float = Field(default=0.5, ge=0.0, le=1.0)
    last_updated: datetime = Field(default_factory=datetime.utcnow)


class EvidenceMetadata(BaseModel):
    """Metadata for evidence."""

    author: Optional[str] = None
    publication_date: Optional[str] = None
    language: str = "en"
    tags: list[str] = Field(default_factory=list)


class EvidenceItem(BaseModel):
    """A piece of collected evidence."""

    id: str
    goal_id: str
    source: Source
    content: str = Field(..., min_length=10)
    metadata: EvidenceMetadata = Field(default_factory=EvidenceMetadata)
    confidence: float = Field(default=0.5, ge=0.0, le=1.0)
    collected_at: datetime = Field(default_factory=datetime.utcnow)
    validated: bool = False


class EvaluatedEvidence(BaseModel):
    """Evidence with evaluation scores."""

    evidence: EvidenceItem
    credibility_score: float = Field(ge=0.0, le=1.0)
    relevance_score: float = Field(ge=0.0, le=1.0)
    freshness_score: float = Field(ge=0.0, le=1.0)
    overall_score: float = Field(ge=0.0, le=1.0)
    evaluation_notes: str = ""
