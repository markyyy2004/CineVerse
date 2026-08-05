"""Unit tests for CleaningPipeline master orchestrator."""

import shutil
import tempfile
import unittest
from pathlib import Path

from src.data_loader.file_loader import FileLoader
from src.data_cleaning.cleaning_pipeline import CleaningPipeline


class TestCleaningPipeline(unittest.TestCase):
    """Test suite for CleaningPipeline end-to-end execution."""

    def setUp(self) -> None:
        """Sets up temporary raw, cleaned, and report directories."""
        self.test_dir = Path(tempfile.mkdtemp())
        self.raw_dir = self.test_dir / "raw"
        self.cleaned_dir = self.test_dir / "cleaned"
        self.reports_dir = self.test_dir / "reports"

        self.raw_dir.mkdir()

        # Seed sample raw data
        FileLoader.save_json(
            [{"id": 1, "username": " alice ", "full_name": "alice smith", "age": 25}],
            self.raw_dir / "users.json",
        )
        FileLoader.save_json(
            [{"id": 101, "title": " inception ", "runtime": 148, "director_id": 1, "actor_ids": [1], "genre_ids": [1]}],
            self.raw_dir / "movies.json",
        )
        FileLoader.save_json([{"id": 1, "name": "christopher nolan"}], self.raw_dir / "directors.json")
        FileLoader.save_json([{"id": 1, "name": "leonardo dicaprio"}], self.raw_dir / "actors.json")
        FileLoader.save_json([{"id": 1, "name": "sci fi"}], self.raw_dir / "genres.json")

    def tearDown(self) -> None:
        """Removes temporary test directory."""
        shutil.rmtree(self.test_dir)

    def test_pipeline_execution(self) -> None:
        """Tests end-to-end cleaning pipeline execution, dataset output, and reports."""
        pipeline = CleaningPipeline(
            raw_dir=self.raw_dir,
            cleaned_dir=self.cleaned_dir,
            reports_dir=self.reports_dir,
        )
        cleaned_datasets, stats = pipeline.run_pipeline(generate_reports=True)

        # Check clean files written
        self.assertTrue((self.cleaned_dir / "users.json").exists())
        self.assertTrue((self.cleaned_dir / "movies.json").exists())
        self.assertTrue((self.reports_dir / "Cleaning_Report.md").exists())
        self.assertTrue((self.reports_dir / "Cleaning_Report.json").exists())

        # Check normalized data
        self.assertEqual(cleaned_datasets["users"][0]["username"], "alice")
        self.assertEqual(cleaned_datasets["users"][0]["full_name"], "Alice Smith")
        self.assertEqual(cleaned_datasets["movies"][0]["title"], "Inception")

        # Check derived features
        self.assertIn("runtime_category", cleaned_datasets["movies"][0])
        self.assertIn("activity_level", cleaned_datasets["users"][0])


if __name__ == "__main__":
    unittest.main()
