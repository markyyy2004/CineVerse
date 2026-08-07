"""Dedicated MLOps logging module writing structured logs to logs/mlops.log."""

import logging
from pathlib import Path
from typing import Optional


def get_mlops_logger(log_file: Optional[Path] = None) -> logging.Logger:
    """Configures and returns dedicated MLOps logger."""
    log_path = log_file or Path("logs/mlops.log")
    log_path.parent.mkdir(parents=True, exist_ok=True)

    logger = logging.getLogger("cineverse_mlops")
    logger.setLevel(logging.INFO)

    if not logger.handlers:
        formatter = logging.Formatter(
            "[%(asctime)s] [%(levelname)s] [MLOps] %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )

        file_handler = logging.FileHandler(log_path, encoding="utf-8")
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

        console_handler = logging.StreamHandler()
        console_handler.setFormatter(formatter)
        logger.addHandler(console_handler)

    return logger


mlops_logger = get_mlops_logger()
