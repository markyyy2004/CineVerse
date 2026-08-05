"""Unit tests for Normalizer module."""

import unittest
from src.data_cleaning.normalizer import Normalizer


class TestNormalizer(unittest.TestCase):
    """Test suite for Normalizer methods."""

    def test_normalize_text(self) -> None:
        """Tests text whitespace stripping and formatting."""
        self.assertEqual(Normalizer.normalize_text("   hello   world  "), "hello world")
        self.assertEqual(Normalizer.normalize_text(""), "")

    def test_normalize_name(self) -> None:
        """Tests person name title casing."""
        self.assertEqual(Normalizer.normalize_name("christopher nolan"), "Christopher Nolan")
        self.assertEqual(Normalizer.normalize_name("  ROBERT DOWNEY JR  "), "Robert Downey Jr")

    def test_normalize_genre_name(self) -> None:
        """Tests genre name standardization."""
        self.assertEqual(Normalizer.normalize_genre_name("sci fi"), "Sci-Fi")
        self.assertEqual(Normalizer.normalize_genre_name("SCIENCE FICTION"), "Sci-Fi")
        self.assertEqual(Normalizer.normalize_genre_name("action"), "Action")

    def test_normalize_datasets(self) -> None:
        """Tests dataset-wide text normalization."""
        datasets = {
            "users": [{"id": 1, "username": " JOHN_DOE ", "full_name": "john doe"}],
            "movies": [{"id": 101, "title": " interstellar "}],
        }
        cleaned, count = Normalizer.normalize_datasets(datasets)
        self.assertGreater(count, 0)
        self.assertEqual(cleaned["users"][0]["username"], "john_doe")
        self.assertEqual(cleaned["users"][0]["full_name"], "John Doe")
        self.assertEqual(cleaned["movies"][0]["title"], "Interstellar")


if __name__ == "__main__":
    unittest.main()
