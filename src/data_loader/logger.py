"""Logging setup specifically for the CineVerse Data Loader module."""

import logging
from pathlib import Path
from typing import Optional

from config.settings import settings
from src.utilities.logger import setup_logger

DATA_LOADER_LOG_FILE: Path = settings.LOGS_DIR / "application.log"


def get_data_loader_logger(
    name: str = "cineverse.data_loader",
    log_file: Optional[Path] = None,
) -> logging.Logger:
    """Configures and returns a dedicated logger for data loader operations.

    Args:
        name: Name of the logger instance.
        log_file: Target log file path. Defaults to logs/application.log.

    Returns:
        logging.Logger: Configured logger writing to log file and console.
    """
    target_path = log_file or DATA_LOADER_LOG_FILE
    return setup_logger(name=name, log_file=target_path)


logger = get_data_loader_logger()
