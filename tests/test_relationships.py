"""Unit tests for RelationshipValidator module."""

import unittest
from src.data_cleaning.relationship_validator import RelationshipValidator


class TestRelationshipValidator(unittest.TestCase):
    """Test suite for RelationshipValidator methods."""

    def test_validate_relationships(self) -> None:
        """Tests purging broken foreign key references."""
        datasets = {
            "users": [
                {
                    "id": 1,
                    "friends": [2, 99],  # 99 is invalid
                    "watched_movies": [101, 999],  # 999 is invalid
                },
                {"id": 2, "friends": [1], "watched_movies": [101]},
            ],
            "movies": [
                {
                    "id": 101,
                    "title": "Movie 1",
                    "director_id": 1,
                    "actor_ids": [10, 99],  # 99 is invalid
                    "genre_ids": [1],
                }
            ],
            "actors": [{"id": 10, "name": "Actor 10"}],
            "directors": [{"id": 1, "name": "Director 1"}],
            "genres": [{"id": 1, "name": "Sci-Fi"}],
            "ratings": [
                {"user_id": 1, "movie_id": 101, "rating": 4.0},
                {"user_id": 99, "movie_id": 101, "rating": 5.0},  # Invalid user 99 -> drop
            ],
        }

        cleaned, broken_cnt = RelationshipValidator.validate_relationships(datasets)
        self.assertGreater(broken_cnt, 0)
        self.assertEqual(cleaned["users"][0]["friends"], [2])
        self.assertEqual(cleaned["users"][0]["watched_movies"], [101])
        self.assertEqual(cleaned["movies"][0]["actor_ids"], [10])
        self.assertEqual(len(cleaned["ratings"]), 1)


if __name__ == "__main__":
    unittest.main()
