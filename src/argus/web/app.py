"""Web API server for Argus."""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, FileResponse
from pydantic import BaseModel
from typing import Optional
import uvicorn

from argus.core.engine import ArgusEngine
from argus.models.goal import GoalInput, Preferences

app = FastAPI(title="Argus Research Intelligence")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/static", StaticFiles(directory="src/argus/web/static"), name="static")


class ResearchRequest(BaseModel):
    title: str
    description: str
    constraints: list[str] = []
    prefer_sources: list[str] = []
    exclude_sources: list[str] = []


class FollowUpRequest(BaseModel):
    goal_id: str
    instruction: str


@app.get("/", response_class=HTMLResponse)
async def root():
    """Serve the main UI."""
    return FileResponse("src/argus/web/static/index.html")


@app.post("/api/research")
async def start_research(request: ResearchRequest):
    """Start a new research."""
    try:
        preferences = Preferences(
            prefer_sources=request.prefer_sources,
            exclude_sources=request.exclude_sources,
        )

        goal_input = GoalInput(
            title=request.title,
            description=request.description,
            constraints=request.constraints,
            preferences=preferences,
        )

        engine = ArgusEngine()
        result = engine.run(goal_input)

        return result

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/followup")
async def follow_up(request: FollowUpRequest):
    """Handle follow-up analysis requests."""
    try:
        engine = ArgusEngine()

        goal_input = GoalInput(
            title=f"{request.instruction}",
            description=f"Follow-up analysis for goal {request.goal_id}: {request.instruction}",
        )

        result = engine.run(goal_input)
        return result

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/health")
async def health():
    """Health check endpoint."""
    return {"status": "ok", "service": "argus"}


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
