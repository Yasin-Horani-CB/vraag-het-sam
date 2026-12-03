"""Application settings, read from environment variables (and from `.env` when it exists)."""

from functools import lru_cache

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """All runtime settings. Secrets are `SecretStr`, so they never show up in logs or reprs."""

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    database_url: SecretStr


@lru_cache
def get_settings() -> Settings:
    """Read the settings once, on first use (not at import time)."""
    return Settings()
