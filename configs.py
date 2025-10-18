from functools import lru_cache
from pydantic import BaseSettings, Field, HttpUrl


class Settings(BaseSettings):
    """Application configuration sourced from environment variables."""

    app_name: str = Field("Test App", env="APP_NAME")
    github_api_base_url: HttpUrl = Field(
        "https://api.github.com",
        env="GITHUB_API_BASE_URL",
    )
    github_timeout_seconds: float = Field(10.0, env="GITHUB_TIMEOUT_SECONDS")
    database_url: str = Field("sqlite+aiosqlite:///./data.db", env="DATABASE_URL")

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


@lru_cache
def get_settings() -> Settings:
    """Return a cached `Settings` instance."""
    return Settings()
