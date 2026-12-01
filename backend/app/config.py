from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_name: str = "AI-Powered Business Operations Automation Agent"
    app_env: str = "development"
    backend_host: str = "0.0.0.0"
    backend_port: int = 8000
    cors_origins: str = "http://localhost:5173"
    database_url: str = (
        "sqlite:///./business_operations.db"
    )
    openai_api_key: str = ""
    openai_model: str = "gpt-4o-mini"
    n8n_base_url: str = "http://localhost:5678"
    n8n_api_key: str = ""
    gmail_integration_mode: str = "mock"
    google_calendar_integration_mode: str = "mock"
    n8n_webhook_token: str = ""

    @property
    def cors_origin_list(self) -> list[str]:
        return [origin.strip() for origin in self.cors_origins.split(",") if origin.strip()]


@lru_cache
def get_settings() -> Settings:
    return Settings()

