"""Unit tests for ProfileFormatter and ProfileExporter modules."""

import shutil
import tempfile
import unittest
from pathlib import Path

from src.models.user import User
from src.user_management.profile_exporter import ProfileExporter
from src.user_management.profile_formatter import ProfileFormatter


class TestProfileFormatterAndExporter(unittest.TestCase):
    """Test suite for ProfileFormatter and ProfileExporter methods."""

    def setUp(self) -> None:
        self.test_dir = Path(tempfile.mkdtemp())
        self.user = User(
            id=1001,
            username="tonystark",
            full_name="Tony Stark",
            age=35,
            bio="Genius, billionaire, playboy, philanthropist.",
            country="USA",
            language="English",
            watched_movies=list(range(100)),
            watchlist=[4, 5],
            favorite_genres=["Action", "Sci-Fi"],
            friends=[2, 3],
            joined_communities=[101],
        )

    def tearDown(self) -> None:
        shutil.rmtree(self.test_dir)

    def test_format_profile_cli(self) -> None:
        """Tests ASCII card rendering."""
        formatted = ProfileFormatter.format_profile_cli(self.user)
        self.assertIn("Tony Stark", formatted)
        self.assertIn("@tonystark", formatted)
        self.assertIn("Movie Buff", formatted)
        self.assertIn("Action, Sci-Fi", formatted)

    def test_export_profile_json_and_txt(self) -> None:
        """Tests profile export to JSON and TXT formats."""
        json_path = ProfileExporter.export_profile_json(self.user, export_dir=self.test_dir)
        self.assertTrue(json_path.exists())
        self.assertTrue(json_path.name.endswith(".json"))

        txt_path = ProfileExporter.export_profile_txt(self.user, export_dir=self.test_dir)
        self.assertTrue(txt_path.exists())
        self.assertTrue(txt_path.name.endswith(".txt"))


if __name__ == "__main__":
    unittest.main()
