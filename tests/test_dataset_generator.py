"""Unit tests for synthetic dataset generation engine."""

import unittest
from config.dataset_config import (
    NUM_ACTORS,
    NUM_AWARDS,
    NUM_COMMUNITIES,
    NUM_COUNTRIES,
    NUM_DIRECTORS,
    NUM_FRIENDSHIPS,
    NUM_GENRES,
    NUM_LANGUAGES,
    NUM_MOVIES,
    NUM_RATINGS,
    NUM_REVIEWS,
    NUM_STREAMING_PLATFORMS,
    NUM_STUDIOS,
    NUM_USERS,
    NUM_WATCHLISTS,
)
from scripts.utils import load_json


class TestDatasetGenerator(unittest.TestCase):
    """Test suite for validating generated raw synthetic datasets."""

    def test_raw_datasets_exist_and_counts(self):
        """Validates that all expected raw JSON dataset files exist with correct record counts."""
        expected_counts = {
            "users.json": NUM_USERS,
            "movies.json": NUM_MOVIES,
            "actors.json": NUM_ACTORS,
            "directors.json": NUM_DIRECTORS,
            "genres.json": NUM_GENRES,
            "communities.json": NUM_COMMUNITIES,
            "reviews.json": NUM_REVIEWS,
            "ratings.json": NUM_RATINGS,
            "friendships.json": NUM_FRIENDSHIPS,
            "watchlists.json": NUM_WATCHLISTS,
            "countries.json": NUM_COUNTRIES,
            "languages.json": NUM_LANGUAGES,
            "studios.json": NUM_STUDIOS,
            "streaming_platforms.json": NUM_STREAMING_PLATFORMS,
            "awards.json": NUM_AWARDS,
        }

        for filename, expected_count in expected_counts.items():
            data = load_json(filename)
            self.assertEqual(
                len(data),
                expected_count,
                f"{filename} record count mismatch: expected {expected_count}, got {len(data)}",
            )

    def test_user_data_quality(self):
        """Validates user records data quality and relationship constraints."""
        users = load_json("users.json")
        user_ids = {u["id"] for u in users}

        self.assertEqual(len(user_ids), len(users), "User IDs must be unique.")

        for user in users[:50]:  # Sample validation
            self.assertGreaterEqual(len(user["watched_movies"]), 10)
            self.assertLessEqual(len(user["watched_movies"]), 250)
            self.assertGreaterEqual(len(user["friends"]), 2)
            self.assertLessEqual(len(user["friends"]), 30)

            # Ensure no self friendship
            self.assertNotIn(user["id"], user["friends"])

    def test_movie_data_quality(self):
        """Validates movie records data quality constraints."""
        movies = load_json("movies.json")
        movie_ids = {m["id"] for m in movies}

        self.assertEqual(len(movie_ids), len(movies), "Movie IDs must be unique.")

        for movie in movies[:50]:
            self.assertGreaterEqual(len(movie["genre_ids"]), 2)
            self.assertLessEqual(len(movie["genre_ids"]), 4)
            self.assertGreaterEqual(len(movie["actor_ids"]), 5)
            self.assertLessEqual(len(movie["actor_ids"]), 20)
            self.assertGreaterEqual(movie["imdb_rating"], 1.0)
            self.assertLessEqual(movie["imdb_rating"], 10.0)

    def test_ratings_data_quality(self):
        """Validates ratings score bounds and uniqueness."""
        ratings = load_json("ratings.json")
        seen_pairs = set()

        for rating in ratings:
            self.assertGreaterEqual(rating["rating"], 1.0)
            self.assertLessEqual(rating["rating"], 5.0)

            pair = (rating["user_id"], rating["movie_id"])
            self.assertNotIn(pair, seen_pairs, f"Duplicate rating for pair {pair}")
            seen_pairs.add(pair)


if __name__ == "__main__":
    unittest.main()
