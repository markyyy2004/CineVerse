"""Unit tests for DataLoader service."""

import unittest
import json
import tempfile
import shutil
from pathlib import Path
from src.data_loader.loader import DataLoader


class TestDataLoader(unittest.TestCase):
    """Test suite for DataLoader class."""

    def setUp(self):
        """Creates a temporary directory for test files."""
        self.test_dir = Path(tempfile.mkdtemp())

    def tearDown(self):
        """Removes temporary test directory."""
        shutil.rmtree(self.test_dir)

    def test_data_loader_initialization(self):
        """Test DataLoader initialization with custom directory."""
        loader = DataLoader(data_dir=self.test_dir)
        self.assertEqual(loader.data_dir, self.test_dir)

    def test_data_loader_load_json_success(self):
        """Test loading valid JSON file."""
        test_file = self.test_dir / "test_data.json"
        dummy_data = [{"id": "1", "name": "Test Entity"}]
        test_file.write_text(json.dumps(dummy_data), encoding="utf-8")

        loader = DataLoader(data_dir=self.test_dir)
        result = loader.load_json("test_data.json")
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["name"], "Test Entity")

    def test_data_loader_file_not_found(self):
        """Test loading non-existent file raises FileNotFoundError."""
        loader = DataLoader(data_dir=self.test_dir)
        with self.assertRaises(FileNotFoundError):
            loader.load_json("non_existent.json")


if __name__ == "__main__":
    unittest.main()

