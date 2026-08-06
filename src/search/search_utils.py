"""Utility functions and logging configuration for CineVerse search engine."""

import logging
import re
import time
from pathlib import Path
from typing import List, Tuple, Callable, Any

from config.settings import settings


def setup_search_logger() -> logging.Logger:
    """Configures and returns dedicated search logger targeting logs/search.log."""
    logger = logging.getLogger("cineverse.search")
    if logger.hasHandlers():
        return logger

    logger.setLevel(logging.INFO)
    formatter = logging.Formatter(settings.LOG_FORMAT)

    # Console output
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)

    # Dedicated log file
    log_file = Path("logs/search.log")
    log_file.parent.mkdir(parents=True, exist_ok=True)
    file_handler = logging.FileHandler(log_file, encoding="utf-8")
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

    return logger


logger = setup_search_logger()


def normalize_query(query: str) -> str:
    """Normalizes a raw search query string by lowercasing and stripping whitespace."""
    if not query:
        return ""
    return re.sub(r"\s+", " ", query.strip().lower())


def tokenize_query(query: str) -> List[str]:
    """Tokenizes a search query string into clean non-empty words."""
    normalized = normalize_query(query)
    if not normalized:
        return []
    # Split on non-alphanumeric characters while keeping alphanumeric tokens
    tokens = re.findall(r"\w+", normalized)
    return [t for t in tokens if len(t) > 0]


def measure_execution_time(func: Callable[..., Any], *args: Any, **kwargs: Any) -> Tuple[Any, float]:
    """Executes a function and returns a tuple of (result, execution_time_ms)."""
    start_time = time.perf_counter()
    result = func(*args, **kwargs)
    elapsed_ms = (time.perf_counter() - start_time) * 1000.0
    return result, elapsed_ms
