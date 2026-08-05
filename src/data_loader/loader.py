"""Data loader service for reading and parsing JSON datasets."""

import json
from pathlib import Path
from typing import Dict, List, Any, Optional

from config.settings import settings
from src.utilities.logger import setup_logger

logger = setup_logger(__name__)


class DataLoader:
    """Handles dataset loading, JSON parsing, and schema validation."""

    def __init__(self, data_dir: Optional[Path] = None):
        """Initializes DataLoader with a target data directory.

        Args:
            data_dir: Path to directory containing JSON datasets. Defaults to settings.RAW_DATA_DIR.
        """
        self.data_dir = data_dir or settings.RAW_DATA_DIR
        logger.info(f"DataLoader initialized with directory: {self.data_dir}")

    def load_json(self, filename: str) -> List[Dict[str, Any]]:
        """Loads and parses a single JSON dataset file.

        Args:
            filename: Name of the JSON file (e.g., 'movies.json').

        Returns:
            List[Dict[str, Any]]: List of entity dictionaries.

        Raises:
            FileNotFoundError: If the file does not exist in data directory.
        """
        file_path = self.data_dir / filename
        if not file_path.exists():
            logger.error(f"Dataset file not found: {file_path}")
            raise FileNotFoundError(f"Dataset file not found: {file_path}")

        try:
            with open(file_path, "r", encoding="utf-8") as f:
                data = json.load(f)
                logger.info(f"Successfully loaded {len(data)} records from {filename}")
                return data
        except json.JSONDecodeError as e:
            logger.error(f"Failed to parse JSON file {filename}: {e}")
            raise

    def load_all_datasets(self) -> Dict[str, List[Dict[str, Any]]]:
        """Loads all available entity datasets from the data directory.

        Returns:
            Dict[str, List[Dict[str, Any]]]: Map of entity names to record lists.
        """
        # Placeholder for Phase 3 implementation
        logger.info("load_all_datasets invoked - placeholder stage.")
        return {}
