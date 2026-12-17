"""Validated environment-based application configuration."""

from functools import lru_cache
from typing import Literal

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    app_name: str = Field(default="NexaRetail API", min_length=1, max_length=80)
    app_version: str = Field(default="0.1.0", pattern=r"^\d+\.\d+\.\d+$")
    app_environment: Literal["development", "test", "staging", "production"] = "development"
    log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"] = "INFO"
    api_prefix: str = Field(default="/api/v1", min_length=2, max_length=32)

    @field_validator("app_name")
    @classmethod
    def app_name_must_not_be_blank(cls, value: str) -> str:
        """Reject whitespace-only application names."""
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("APP_NAME must not be blank")
        return cleaned

    @field_validator("api_prefix")
    @classmethod
    def api_prefix_must_be_a_path(cls, value: str) -> str:
        """Require an absolute URL path without a trailing slash."""
        cleaned = value.strip()
        if not cleaned.startswith("/") or cleaned.endswith("/"):
            raise ValueError("API_PREFIX must start with '/' and must not end with '/'")
        if "//" in cleaned or " " in cleaned:
            raise ValueError("API_PREFIX must not contain spaces or repeated slashes")
        return cleaned


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Return cached settings; invalid environment values fail at startup."""
    return Settings()
