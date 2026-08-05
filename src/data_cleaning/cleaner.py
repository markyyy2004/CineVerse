"""Data cleaner module for dataset validation, normalization, and deduplication."""

from typing import List, Dict, Any

from src.utilities.logger import setup_logger

logger = setup_logger(__name__)


class DataCleaner:
    """Provides methods to clean, sanitize, and validate raw JSON dataset records."""

    def __init__(self):
        """Initializes DataCleaner instance."""
        logger.info("DataCleaner initialized.")

    def clean_records(self, records: List[Dict[str, Any]], primary_key: str) -> List[Dict[str, Any]]:
        """Deduplicates and cleans a list of raw record dictionaries.

        Args:
            records: Raw records to clean.
            primary_key: Field name used to uniquely identify records.

        Returns:
            List[Dict[str, Any]]: Sanitized and deduplicated records list.
        """
        if not records:
            return []

        seen_keys = set()
        cleaned_list = []

        for record in records:
            key_val = record.get(primary_key)
            if key_val and key_val not in seen_keys:
                seen_keys.add(key_val)
                cleaned_list.append(record)

        logger.info(f"Cleaned {len(records)} raw records down to {len(cleaned_list)} unique entries.")
        return cleaned_list

    def validate_schema(self, record: Dict[str, Any], required_fields: List[str]) -> bool:
        """Validates that a record contains all required schema fields.

        Args:
            record: Record dictionary to inspect.
            required_fields: List of expected field names.

        Returns:
            bool: True if valid, False otherwise.
        """
        for field_name in required_fields:
            if field_name not in record or record[field_name] is None:
                logger.warning(f"Validation failure: missing required field '{field_name}' in record.")
                return False
        return True
