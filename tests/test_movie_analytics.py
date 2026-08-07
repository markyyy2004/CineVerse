"""Unit tests for MovieAnalytics module."""

import unittest
from src.analytics.movie_analytics import MovieAnalytics
from src.models.movie import Movie


class TestMovieAnalytics(unittest.TestCase):
    """Test suite for MovieAnalytics."""

    def setUp(self):
        """Sets up mock movie data."""
        self.movies = [
            Movie(
                movie_id="m1",
                title="Interstellar",
                release_year=2014,
                duration_minutes=169,
                synopsis="Space exploration",
                director_id="d1",
                genre_ids=["Sci-Fi", "Drama"],
                average_rating=4.9,
                vote_count=1000,
                country_id="USA",
            ),
            Movie(
                movie_id="m2",
                title="Hidden Masterpiece",
                release_year=2021,
                duration_minutes=110,
                synopsis="Indie gem",
                director_id="d2",
                genre_ids=["Drama"],
                average_rating=4.5,
                vote_count=50,
                country_id="UK",
            ),
            Movie(
                movie_id="m3",
                title="Low Rated Movie",
                release_year=2018,
                duration_minutes=90,
                synopsis="Flop",
                director_id="d3",
                genre_ids=["Action"],
                average_rating=2.1,
                vote_count=200,
                country_id="USA",
            ),
        ]
        self.analytics = MovieAnalytics(self.movies)

    def test_total_movies(self):
        """Tests total movie count calculation."""
        self.assertEqual(self.analytics.get_total_movies(), 3)

    def test_highest_and_lowest_rated_movie(self):
        """Tests highest and lowest rated movie identification."""
        highest = self.analytics.get_highest_rated_movie()
        lowest = self.analytics.get_lowest_rated_movie()
        self.assertIsNotNone(highest)
        self.assertIsNotNone(lowest)
        self.assertEqual(highest.title, "Interstellar")
        self.assertEqual(lowest.title, "Low Rated Movie")

    def test_hidden_gems(self):
        """Tests hidden gems extraction logic."""
        gems = self.analytics.get_hidden_gems(min_rating=4.0, max_votes=100)
        self.assertTrue(any(m.title == "Hidden Masterpiece" for m in gems))

    def test_genre_distribution(self):
        """Tests distribution by genre."""
        dist = self.analytics.get_distribution_by_genre()
        self.assertEqual(dist.get("Drama"), 2)
        self.assertEqual(dist.get("Sci-Fi"), 1)


if __name__ == "__main__":
    unittest.main()
