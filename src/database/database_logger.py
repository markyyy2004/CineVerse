"""Database logging utility module for CineVerse application."""

import logging
from pathlib import Path
from typing import Optional
from src.utilities.logger import setup_logger

db_log_file = Path("logs/database.log")
db_logger = setup_logger("database", log_file=db_log_file)


def get_db_logger() -> logging.Logger:
    """Returns the dedicated database logger instance."""
    return db_logger
