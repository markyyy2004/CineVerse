"""Central configuration settings for the CineVerse application."""

import os
from pathlib import Path
from dataclasses import dataclass, field


@dataclass(frozen=True)
class Settings:
    """Immutable application settings configuration."""

    # Project Paths
    BASE_DIR: Path = Path(__file__).resolve().parent.parent
    DATA_DIR: Path = field(default_factory=lambda: Path(__file__).resolve().parent.parent / "data")
    RAW_DATA_DIR: Path = field(default_factory=lambda: Path(__file__).resolve().parent.parent / "data" / "raw")
    CLEANED_DATA_DIR: Path = field(default_factory=lambda: Path(__file__).resolve().parent.parent / "data" / "cleaned")
    GENERATED_DATA_DIR: Path = field(default_factory=lambda: Path(__file__).resolve().parent.parent / "data" / "generated")
    LOGS_DIR: Path = field(default_factory=lambda: Path(__file__).resolve().parent.parent / "logs")

    # Application Configuration
    APP_NAME: str = "CineVerse"
    APP_VERSION: str = "1.0.0"
    TAGLINE: str = "The Social Network for Movie Lovers"
    DEBUG: bool = os.getenv("CINEVERSE_DEBUG", "False").lower() in ("true", "1", "t")

    # Logging Configuration
    LOG_FILE: Path = field(default_factory=lambda: Path(__file__).resolve().parent.parent / "logs" / "cineverse.log")
    LOG_LEVEL: str = os.getenv("CINEVERSE_LOG_LEVEL", "INFO")
    LOG_FORMAT: str = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"


# Instantiated global settings object
settings = Settings()
