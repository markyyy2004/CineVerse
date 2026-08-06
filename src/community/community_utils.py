"""Utility functions and logging setup for CineVerse community package."""

import logging
import time
from pathlib import Path
from typing import Callable, Tuple, Any
from config.settings import settings


def setup_community_logger() -> logging.Logger:
    """Configures and returns dedicated logger writing to logs/community.log."""
    logger = logging.getLogger("cineverse.community")
    if logger.hasHandlers():
        return logger

    logger.setLevel(logging.INFO)
    formatter = logging.Formatter(settings.LOG_FORMAT)

    # Console Handler
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)

    # File Handler
    log_file = Path("logs/community.log")
    log_file.parent.mkdir(parents=True, exist_ok=True)
    file_handler = logging.FileHandler(log_file, encoding="utf-8")
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

    return logger


logger = setup_community_logger()


def measure_execution_time(func: Callable[..., Any], *args: Any, **kwargs: Any) -> Tuple[Any, float]:
    """Executes a function and returns a tuple of (result, execution_time_ms)."""
    start_time = time.perf_counter()
    result = func(*args, **kwargs)
    elapsed_ms = (time.perf_counter() - start_time) * 1000.0
    return result, elapsed_ms
