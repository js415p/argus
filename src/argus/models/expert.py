"""Expert model for Argus."""

from datetime import datetime

from pydantic import BaseModel, Field


class Expert(BaseModel):
    """An expert in a specific field."""

    id: str
    name: str
    field: str
    affiliation: str | None = None
    influence: float = Field(default=0.5, ge=0.0, le=1.0)
    citation_count: int = Field(default=0, ge=0)
    recent_activity: datetime = Field(default_factory=datetime.utcnow)
    expertise_score: float = Field(default=0.5, ge=0.0, le=1.0)
