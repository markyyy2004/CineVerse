"""Centralized logging module for CineVerse application."""

import logging
import sys
from pathlib import Path
from typing import Optional

from config.settings import settings


def setup_logger(
    name: str = "cineverse",
    log_file: Optional[Path] = None,
    level: str = settings.LOG_LEVEL,
) -> logging.Logger:
    """Configures and returns a Logger instance.

    Args:
        name: Name of the logger instance.
        log_file: File path to save logs. Defaults to settings.LOG_FILE.
        level: Logging level (e.g., 'INFO', 'DEBUG').

    Returns:
        logging.Logger: Configured logger instance.
    """
    logger = logging.getLogger(name)

    # Avoid duplicate handlers if logger is already initialized
    if logger.hasHandlers():
        return logger

    logger.setLevel(getattr(logging, level.upper(), logging.INFO))

    # Formatter
    formatter = logging.getLoggerClass().manager.loggerDict.get(name)
    log_format = logging.Formatter(settings.LOG_FORMAT)

    # Console Handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(log_format)
    logger.addHandler(console_handler)

    # File Handler
    target_log_file = log_file or settings.LOG_FILE
    target_log_file.parent.mkdir(parents=True, exist_ok=True)

    file_handler = logging.FileHandler(target_log_file, encoding="utf-8")
    file_handler.setFormatter(log_format)
    logger.addHandler(file_handler)

    return logger
