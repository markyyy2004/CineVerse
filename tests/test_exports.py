"""Unit tests for ExportManager."""

import unittest
import shutil
from pathlib import Path
from src.analytics.export_manager import ExportManager


class TestExports(unittest.TestCase):
    """Test suite for ExportManager class."""

    def setUp(self):
        """Sets up temporary test output directory."""
        self.test_export_dir = Path("tests/scratch_exports")
        self.test_export_dir.mkdir(parents=True, exist_ok=True)
        self.manager = ExportManager(output_dir=self.test_export_dir)
        self.dummy_data = {
            "users": {"total": 5000, "active": 3500},
            "movies": {"total": 10000, "avg_rating": 4.38},
        }

    def tearDown(self):
        """Cleans up exported test files."""
        if self.test_export_dir.exists():
            shutil.rmtree(self.test_export_dir, ignore_errors=True)

    def test_export_json(self):
        """Tests JSON export."""
        path = self.manager.export_json(self.dummy_data, "test.json")
        self.assertTrue(path.exists())

    def test_export_csv(self):
        """Tests CSV export."""
        path = self.manager.export_csv(self.dummy_data, "test.csv")
        self.assertTrue(path.exists())

    def test_export_excel(self):
        """Tests Excel (.xlsx) export."""
        path = self.manager.export_excel(self.dummy_data, "test.xlsx")
        self.assertTrue(path.exists())

    def test_export_markdown(self):
        """Tests Markdown (.md) export."""
        path = self.manager.export_markdown("# Header\nContent", "test.md")
        self.assertTrue(path.exists())

    def test_export_pdf(self):
        """Tests PDF (.pdf) export."""
        path = self.manager.export_pdf("Test Report", self.dummy_data, "test.pdf")
        self.assertTrue(path.exists())


if __name__ == "__main__":
    unittest.main()
