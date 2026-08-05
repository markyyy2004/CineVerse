"""Utility helper routines and logger configuration for the Data Cleaning Engine."""

import copy
import logging
from pathlib import Path
from typing import Any, Dict, List

from config.settings import settings
from src.utilities.logger import setup_logger

CLEANING_LOG_FILE: Path = settings.LOGS_DIR / "cleaning.log"


def get_cleaning_logger(
    name: str = "cineverse.data_cleaning",
    log_file: Path = CLEANING_LOG_FILE,
) -> logging.Logger:
    """Configures and returns a dedicated logger for the Data Cleaning Engine.

    Args:
        name: Logger module name.
        log_file: Path to cleaning log file. Defaults to logs/cleaning.log.

    Returns:
        logging.Logger instance writing to logs/cleaning.log and console.
    """
    return setup_logger(name=name, log_file=log_file)


logger = get_cleaning_logger()


def dedupe_list(items: List[Any]) -> List[Any]:
    """Removes duplicate items from a list while preserving original insertion order.

    Args:
        items: List containing elements to deduplicate.

    Returns:
        List with duplicates removed.
    """
    if not items:
        return []
    seen = set()
    result = []
    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result


def deep_copy_dataset(records: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Creates a deep copy of a list of record dictionaries."""
    return copy.deepcopy(records)
