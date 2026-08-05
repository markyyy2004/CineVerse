"""Unit tests for MissingValueHandler module."""

import unittest
from src.data_cleaning.missing_value_handler import MissingValueHandler


class TestMissingValueHandler(unittest.TestCase):
    """Test suite for MissingValueHandler methods."""

    def test_handle_users_missing_fields(self) -> None:
        """Tests filling missing fields in user records."""
        raw_users = [
            {"id": 1, "username": "", "full_name": None, "age": 200, "bio": ""},
            {"id": 2, "username": "valid", "full_name": "Valid User", "age": 25},
            {"username": "no_id"},  # Missing ID -> should drop
        ]
        cleaned, fixed, dropped = MissingValueHandler.handle_users(raw_users)
        self.assertEqual(len(cleaned), 2)
        self.assertEqual(dropped, 1)
        self.assertGreater(fixed, 0)
        self.assertEqual(cleaned[0]["username"], "user_1")
        self.assertEqual(cleaned[0]["full_name"], "User 1")
        self.assertEqual(cleaned[0]["age"], 25)

    def test_handle_movies_missing_fields(self) -> None:
        """Tests filling missing fields in movie records."""
        raw_movies = [
            {"id": 101, "title": "Test Movie", "runtime": -5, "imdb_rating": None},
            {"id": None, "title": "No ID Movie"},  # Drop
        ]
        cleaned, fixed, dropped = MissingValueHandler.handle_movies(raw_movies)
        self.assertEqual(len(cleaned), 1)
        self.assertEqual(dropped, 1)
        self.assertEqual(cleaned[0]["runtime"], 100)
        self.assertEqual(cleaned[0]["imdb_rating"], 5.0)

    def test_handle_reviews_missing_text(self) -> None:
        """Tests dropping reviews with missing text."""
        raw_reviews = [
            {"id": 1, "user_id": 1, "movie_id": 10, "review": "Great movie!"},
            {"id": 2, "user_id": 1, "movie_id": 20, "review": "   "},  # Empty text -> drop
        ]
        cleaned, fixed, dropped = MissingValueHandler.handle_reviews(raw_reviews)
        self.assertEqual(len(cleaned), 1)
        self.assertEqual(dropped, 1)


if __name__ == "__main__":
    unittest.main()
