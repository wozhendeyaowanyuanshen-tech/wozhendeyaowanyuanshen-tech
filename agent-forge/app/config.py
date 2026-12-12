"""Settings loaded from environment / .env file."""

from __future__ import annotations

from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Runtime configuration for the agent service."""

    model_config = SettingsConfigDict(
        env_file=".env", env_file_encoding="utf-8", extra="ignore"
    )

    app_name: str = "agent-forge"
    environment: str = "dev"
    agent_name: str = "forge-agent"
    max_iterations: int = 2
    allowed_hosts: list[str] = ["*"]
    cors_origins: list[str] = ["*"]


@lru_cache
def get_settings() -> Settings:
    """Return a cached settings instance."""
    return Settings()
