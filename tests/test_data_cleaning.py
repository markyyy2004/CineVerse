"""Unit tests for DataCleaner service."""

import unittest
from src.data_cleaning.cleaner import DataCleaner


class TestDataCleaner(unittest.TestCase):
    """Test suite for DataCleaner class."""

    def test_clean_records_deduplication(self):
        """Test DataCleaner deduplicates records based on primary key."""
        cleaner = DataCleaner()
        raw_records = [
            {"id": "USR-1", "name": "Alice"},
            {"id": "USR-2", "name": "Bob"},
            {"id": "USR-1", "name": "Alice Duplicate"},
        ]
        cleaned = cleaner.clean_records(raw_records, primary_key="id")
        self.assertEqual(len(cleaned), 2)
        self.assertEqual(cleaned[0]["name"], "Alice")
        self.assertEqual(cleaned[1]["name"], "Bob")

    def test_validate_schema(self):
        """Test schema validation functionality."""
        cleaner = DataCleaner()
        record = {"id": "1", "title": "Inception"}
        self.assertTrue(cleaner.validate_schema(record, required_fields=["id", "title"]))
        self.assertFalse(cleaner.validate_schema(record, required_fields=["id", "missing_field"]))


if __name__ == "__main__":
    unittest.main()

