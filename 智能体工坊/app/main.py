"""FastAPI application entry point.

Middleware layout follows rafsaf/minimal-fastapi-postgres-template (MIT),
with the database / auth routers removed and a LangGraph router added.
"""

from __future__ import annotations

import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware

from app.api.routes import health_router, router as agent_router
from app.config import get_settings

logger = logging.getLogger(__name__)
settings = get_settings()


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Startup / shutdown hooks."""
    logger.info("%s ready (%s)", settings.app_name, settings.environment)
    yield
    logger.info("%s stopped", settings.app_name)


app = FastAPI(
    title="agent-forge",
    version="0.1.0",
    description="LangGraph + FastAPI agent development scaffold",
    docs_url="/",
    openapi_url="/openapi.json",
    lifespan=lifespan,
)

app.include_router(agent_router)
app.include_router(health_router)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[origin.rstrip("/") for origin in settings.cors_origins],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.add_middleware(
    TrustedHostMiddleware,
    allowed_hosts=settings.allowed_hosts,
)
