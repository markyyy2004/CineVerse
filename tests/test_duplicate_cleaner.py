"""Unit tests for DuplicateCleaner module."""

import unittest
from src.data_cleaning.duplicate_cleaner import DuplicateCleaner


class TestDuplicateCleaner(unittest.TestCase):
    """Test suite for DuplicateCleaner methods."""

    def test_clean_entity_duplicates(self) -> None:
        """Tests primary key deduplication."""
        raw = [
            {"id": 1, "name": "User 1"},
            {"id": 2, "name": "User 2"},
            {"id": 1, "name": "User 1 Dup"},
        ]
        cleaned, dupes = DuplicateCleaner.clean_entity_duplicates(raw, id_field="id", entity_name="User")
        self.assertEqual(len(cleaned), 2)
        self.assertEqual(dupes, 1)
        self.assertEqual(cleaned[0]["name"], "User 1")

    def test_clean_pair_duplicates(self) -> None:
        """Tests pair compound key deduplication."""
        ratings = [
            {"user_id": 1, "movie_id": 10, "rating": 4.0},
            {"user_id": 1, "movie_id": 20, "rating": 5.0},
            {"user_id": 1, "movie_id": 10, "rating": 3.0},  # Duplicate
        ]
        cleaned, dupes = DuplicateCleaner.clean_pair_duplicates(ratings, ("user_id", "movie_id"), "Rating")
        self.assertEqual(len(cleaned), 2)
        self.assertEqual(dupes, 1)

    def test_clean_user_internal_duplicates(self) -> None:
        """Tests internal list deduplication for users."""
        users = [
            {
                "id": 1,
                "friends": [2, 3, 2, 4],
                "watched_movies": [101, 102, 101],
            }
        ]
        cleaned_users, dupes = DuplicateCleaner.clean_user_internal_duplicates(users)
        self.assertEqual(cleaned_users[0]["friends"], [2, 3, 4])
        self.assertEqual(cleaned_users[0]["watched_movies"], [101, 102])
        self.assertEqual(dupes, 2)


if __name__ == "__main__":
    unittest.main()
