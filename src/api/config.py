"""FastAPI application configuration settings."""

import os
from pathlib import Path
from pydantic import BaseModel


class APIConfig(BaseModel):
    """Configuration settings for the CineVerse REST API."""

    PROJECT_NAME: str = "CineVerse API"
    VERSION: str = "1.0.0"
    API_V1_PREFIX: str = "/api/v1"
    
    # JWT Security Settings
    SECRET_KEY: str = os.getenv("CINEVERSE_SECRET_KEY", "cineverse_super_secret_jwt_key_2026_production")
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24  # 24 hours
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7  # 7 days
    
    # External API Keys
    TMDB_API_KEY: str = os.getenv("TMDB_API_KEY", "")
    YOUTUBE_API_KEY: str = os.getenv("YOUTUBE_API_KEY", "")

    # Pagination Defaults
    DEFAULT_PAGE: int = 1
    DEFAULT_LIMIT: int = 20
    MAX_LIMIT: int = 100

    # API Log path
    API_LOG_FILE: Path = Path("logs/api.log")


settings = APIConfig()
