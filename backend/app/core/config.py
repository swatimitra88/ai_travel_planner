from pydantic_settings import BaseSettings
from pydantic import Field, field_validator
from typing import List
import os


class Settings(BaseSettings):
    # Application
    app_name: str = "Atlas - AI Travel Planner"
    app_env: str = "development"
    debug: bool = True
    secret_key: str = "change-me-in-production"

    # OpenAI
    openai_api_key: str = Field(..., env="OPENAI_API_KEY")
    openai_model: str = "gpt-4o"
    openai_max_tokens: int = 1500
    openai_temperature: float = 0.7

    # Database
    database_url: str = Field(..., env="DATABASE_URL")
    database_pool_size: int = 10
    database_max_overflow: int = 20

    # CORS — accepts comma-separated string from env or a list
    cors_origins: List[str] = ["http://localhost:3000", "http://localhost:5173", "http://localhost:5175"]

    @field_validator("cors_origins", mode="before")
    @classmethod
    def parse_cors_origins(cls, v):
        if isinstance(v, str):
            return [o.strip() for o in v.split(",") if o.strip()]
        return v

    # Logging
    log_level: str = "INFO"
    log_format: str = "json"

    # Session
    session_ttl_hours: int = 24
    max_session_history: int = 20

    class Config:
        env_file = os.path.join(os.path.dirname(__file__), "../../.env")
        env_file_encoding = "utf-8"
        case_sensitive = False


settings = Settings()
