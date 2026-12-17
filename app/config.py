import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    app_name: str
    app_version: str
    environment: str


def load_settings() -> Settings:
    environment = os.getenv("APP_ENV", "development").strip().lower()
    app_name = os.getenv("APP_NAME", "nexaretail-orders-api").strip()
    app_version = os.getenv("APP_VERSION", "1.0.0").strip()
    if environment not in {"development", "test", "staging", "production"}:
        raise RuntimeError("APP_ENV must be development, test, staging, or production.")
    if not app_name or not app_version:
        raise RuntimeError("APP_NAME and APP_VERSION must not be empty.")
    return Settings(app_name, app_version, environment)


settings = load_settings()
