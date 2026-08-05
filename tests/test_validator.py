"""Unit tests for DatasetValidator engine."""

import unittest
from src.data_loader.exceptions import (
    DuplicateIDError,
    InvalidReferenceError,
    ValidationError,
)
from src.data_loader.validators import DatasetValidator


class TestDatasetValidator(unittest.TestCase):
    """Test suite for DatasetValidator validation rules."""

    def test_duplicate_id_error(self) -> None:
        """Tests that duplicate IDs trigger DuplicateIDError."""
        duplicate_users = [
            {"id": 1, "username": "u1", "full_name": "User One", "age": 20},
            {"id": 1, "username": "u2", "full_name": "User Two", "age": 22},
        ]
        with self.assertRaises(DuplicateIDError):
            DatasetValidator.validate_users(duplicate_users)

    def test_missing_required_keys(self) -> None:
        """Tests that missing required keys trigger ValidationError."""
        incomplete_user = [
            {"id": 1, "username": "u1"}  # Missing full_name and age
        ]
        with self.assertRaises(ValidationError):
            DatasetValidator.validate_users(incomplete_user)

    def test_invalid_user_age(self) -> None:
        """Tests that out of range age triggers ValidationError."""
        invalid_age_user = [
            {"id": 1, "username": "u1", "full_name": "User One", "age": 10}  # < 13
        ]
        with self.assertRaises(ValidationError):
            DatasetValidator.validate_users(invalid_age_user)

    def test_invalid_movie_runtime_and_rating(self) -> None:
        """Tests movie validation for invalid runtime or imdb rating."""
        bad_movie_runtime = [
            {
                "id": 1,
                "title": "Bad Movie",
                "director_id": 1,
                "actor_ids": [1],
                "genre_ids": [1],
                "runtime": 0,
            }
        ]
        with self.assertRaises(ValidationError):
            DatasetValidator.validate_movies(bad_movie_runtime)

        bad_movie_rating = [
            {
                "id": 1,
                "title": "Bad Rating",
                "director_id": 1,
                "actor_ids": [1],
                "genre_ids": [1],
                "runtime": 120,
                "imdb_rating": 15.0,  # > 10.0
            }
        ]
        with self.assertRaises(ValidationError):
            DatasetValidator.validate_movies(bad_movie_rating)

    def test_invalid_foreign_key_reference(self) -> None:
        """Tests that invalid director reference in movie raises InvalidReferenceError."""
        movies = [
            {
                "id": 1,
                "title": "Test Movie",
                "director_id": 999,  # Non-existent director
                "actor_ids": [1],
                "genre_ids": [1],
                "runtime": 100,
            }
        ]
        ref_data = {"directors": {1, 2, 3}}  # 999 is missing
        with self.assertRaises(InvalidReferenceError):
            DatasetValidator.validate_movies(movies, reference_data=ref_data)

    def test_self_friendship_error(self) -> None:
        """Tests that self friendship raises ValidationError."""
        self_friendship = [{"user_id": 1, "friend_id": 1}]
        with self.assertRaises(ValidationError):
            DatasetValidator.validate_friendships(self_friendship)

    def test_empty_review_text(self) -> None:
        """Tests that empty review text raises ValidationError."""
        empty_review = [{"id": 1, "user_id": 1, "movie_id": 1, "review": "   "}]
        with self.assertRaises(ValidationError):
            DatasetValidator.validate_reviews(empty_review)



class TestProfileValidator(unittest.TestCase):
    """Test suite for ProfileValidator rules."""

    def test_username_validation(self) -> None:
        """Tests username constraints."""
        from src.user_management.profile_utils import InvalidUsernameError
        from src.user_management.profile_validator import ProfileValidator

        self.assertTrue(ProfileValidator.validate_username("iron_man"))

        with self.assertRaises(InvalidUsernameError):
            ProfileValidator.validate_username("ab")  # Too short (<3)

        with self.assertRaises(InvalidUsernameError):
            ProfileValidator.validate_username("iron man")  # Spaces

        with self.assertRaises(InvalidUsernameError):
            ProfileValidator.validate_username("iron!man")  # Special char

    def test_age_validation(self) -> None:
        """Tests age constraints."""
        from src.user_management.profile_utils import InvalidAgeError
        from src.user_management.profile_validator import ProfileValidator

        self.assertTrue(ProfileValidator.validate_age(25))

        with self.assertRaises(InvalidAgeError):
            ProfileValidator.validate_age(10)  # < 13

        with self.assertRaises(InvalidAgeError):
            ProfileValidator.validate_age(120)  # > 100


if __name__ == "__main__":
    unittest.main()
