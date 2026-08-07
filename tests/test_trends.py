"""Unit tests for TrendDetectionEngine."""

import unittest
from src.analytics.trend_detection import TrendDetectionEngine
from src.models.movie import Movie
from src.models.actor import Actor
from src.models.community import Community


class TestTrends(unittest.TestCase):
    """Test suite for TrendDetectionEngine."""

    def setUp(self):
        """Sets up mock data for trend detection."""
        self.movies = [
            Movie(
                movie_id="m1",
                title="Dune Part 2",
                release_year=2024,
                duration_minutes=166,
                synopsis="Sci fi epic",
                director_id="d1",
                genre_ids=["Sci-Fi"],
                average_rating=4.9,
                vote_count=800,
            ),
            Movie(
                movie_id="m2",
                title="Classic Film",
                release_year=1972,
                duration_minutes=175,
                synopsis="Classic drama",
                director_id="d2",
                genre_ids=["Drama"],
                average_rating=4.2,
                vote_count=100,
            ),
        ]
        self.actors = [Actor(actor_id="a1", name="Timothée Chalamet", birth_year=1995, nationality="USA", known_for_movie_ids=["m1"])]
        self.communities = [Community(community_id="c1", name="Sci-Fi Fans", description="Desc", creator_id="1", member_count=150)]
        self.engine = TrendDetectionEngine(self.movies, self.actors, communities=self.communities)

    def test_trending_movies(self):
        """Tests trending movies ranking by trend score."""
        trending = self.engine.get_trending_movies(limit=2)
        self.assertEqual(len(trending), 2)
        self.assertEqual(trending[0]["title"], "Dune Part 2")

    def test_detect_all_trends(self):
        """Tests complete trend detection response structure."""
        trends = self.engine.detect_all_trends()
        self.assertIn("trending_movies", trends)
        self.assertIn("trending_actors", trends)
        self.assertIn("trending_communities", trends)
        self.assertIn("trending_searches", trends)


if __name__ == "__main__":
    unittest.main()
