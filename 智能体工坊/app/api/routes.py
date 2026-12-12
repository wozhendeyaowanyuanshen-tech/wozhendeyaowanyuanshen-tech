"""Routers for health check and agent execution."""

from __future__ import annotations

from fastapi import APIRouter, HTTPException

from app.agent.graph import run_agent
from app.config import get_settings
from app.schemas import AgentRunRequest, AgentRunResponse, HealthResponse

router = APIRouter(prefix="/v1/agents", tags=["agents"])
health_router = APIRouter(tags=["health"])


@health_router.get("/health", response_model=HealthResponse)
async def health() -> HealthResponse:
    """Liveness probe."""
    settings = get_settings()
    return HealthResponse(
        status="ok", app=settings.app_name, environment=settings.environment
    )


@router.post("/run", response_model=AgentRunResponse)
async def run(payload: AgentRunRequest) -> AgentRunResponse:
    """Execute the LangGraph agent and return its structured result."""
    try:
        result = await run_agent(payload.task, payload.max_iterations)
    except Exception as exc:  # noqa: BLE001 - surface graph errors to the client
        raise HTTPException(status_code=500, detail=str(exc)) from exc

    return AgentRunResponse(
        task=result["task"],
        answer=result["answer"],
        plan=result["plan"],
        draft=result["draft"],
        critique=result["critique"],
        iterations=result["iterations"],
    )
