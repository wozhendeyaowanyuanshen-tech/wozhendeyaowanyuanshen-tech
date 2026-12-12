"""Request and response schemas for the HTTP layer."""

from __future__ import annotations

from pydantic import BaseModel, Field


class AgentRunRequest(BaseModel):
    """Payload for running the agent graph."""

    task: str = Field(min_length=1, max_length=4000)
    max_iterations: int = Field(default=2, ge=1, le=5)


class AgentRunResponse(BaseModel):
    """Result of one agent run."""

    task: str
    answer: str
    plan: list[str]
    draft: str
    critique: str
    iterations: int


class HealthResponse(BaseModel):
    """Service health payload."""

    status: str
    app: str
    environment: str
