"""
Application Configuration Module.

Uses Pydantic settings for env-driven configuration and validation.
"""

import logging
from functools import lru_cache
from typing import Any, ClassVar

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

logger = logging.getLogger(__name__)


class Settings(BaseSettings):
    """
    Application settings loaded from environment variables.
    """

    model_config: ClassVar[SettingsConfigDict] = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    app_name: str = Field(default="Event Scheduler API")
    app_env: str = Field(default="development")
    debug: bool = Field(default=False)

    pocketbase_url: str = Field(default="http://localhost:8090")
    pocketbase_admin_email: str = Field(default="")
    pocketbase_admin_password: str = Field(default="")

    jwt_secret_key: str = Field(default="")
    jwt_algorithm: str = Field(default="HS256")
    jwt_expiry_minutes: int = Field(default=60)

    cors_origins: list[str] = Field(
        default=["http://localhost:3000", "http://localhost:8080"]
    )

    log_level: str = Field(default="INFO")

    @field_validator("app_env")
    @classmethod
    def validate_environment(cls, value: str) -> str:
        """
        Ensure the environment value is one of the allowed options.
        """
        allowed = {"development", "staging", "production", "test"}
        normalized = value.lower()
        if normalized not in allowed:
            raise ValueError(f"app_env must be one of {allowed}")
        return normalized

    @field_validator("cors_origins", mode="before")
    @classmethod
    def parse_cors_origins(cls, value: Any) -> list[str]:
        """
        Accept both list and comma-delimited string for CORS origins.
        """
        if isinstance(value, str):
            return [item.strip() for item in value.split(",") if item.strip()]
        return value


@lru_cache
def get_settings() -> Settings:
    """
    Cached settings instance to avoid re-parsing environment.
    """
    settings = Settings()
    logger.debug("Settings loaded: %s", settings.model_dump())
    return settings
