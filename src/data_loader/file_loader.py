"""Low-level file loader module for JSON serialization and deserialization.

This module is strictly responsible for file I/O operations using pathlib.
"""

import json
from pathlib import Path
from typing import Any, Union

from src.data_loader.exceptions import CorruptedFileError, DatasetNotFoundError
from src.data_loader.logger import logger


class FileLoader:
    """Provides low-level JSON reading, writing, and existence checking."""

    @staticmethod
    def load_json(file_path: Union[Path, str]) -> Any:
        """Reads and parses a JSON file from disk.

        Args:
            file_path: Path to the target JSON file.

        Returns:
            Parsed JSON content (typically List[Dict[str, Any]] or Dict[str, Any]).

        Raises:
            DatasetNotFoundError: If the specified file does not exist.
            CorruptedFileError: If the file contains malformed JSON or cannot be read.
        """
        path = Path(file_path)
        if not path.exists():
            logger.error(f"Dataset file not found: {path}")
            raise DatasetNotFoundError(f"Dataset file not found at path: {path}")

        try:
            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)
                record_count = len(data) if isinstance(data, list) else 1
                logger.info(f"Loaded {record_count} records from {path.name}")
                return data
        except json.JSONDecodeError as e:
            logger.error(f"Failed to parse JSON file {path}: {e}")
            raise CorruptedFileError(f"Corrupted JSON file at {path}: {e}") from e
        except Exception as e:
            logger.error(f"Unexpected error reading file {path}: {e}")
            raise CorruptedFileError(f"Failed to read file {path}: {e}") from e

    @staticmethod
    def save_json(data: Any, file_path: Union[Path, str], indent: int = 2) -> Path:
        """Writes data to a JSON file, automatically creating parent directories.

        Args:
            data: Data payload to serialize.
            file_path: Target destination path.
            indent: Formatting indentation level.

        Returns:
            Path object pointing to the written file.
        """
        path = Path(file_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=indent, ensure_ascii=False)
        logger.info(f"Saved JSON payload to {path}")
        return path

    @staticmethod
    def file_exists(file_path: Union[Path, str]) -> bool:
        """Checks whether a file exists at the given path."""
        return Path(file_path).exists()
