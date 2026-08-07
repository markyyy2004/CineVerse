"""Unit tests for UserAnalytics module."""

import unittest
from src.analytics.user_analytics import UserAnalytics
from src.models.user import User


class TestUserAnalytics(unittest.TestCase):
    """Test suite for UserAnalytics."""

    def setUp(self):
        """Sets up mock user data."""
        self.users = [
            User(
                id=1,
                username="alice",
                country="USA",
                language="English",
                watched_movies=["m1", "m2", "m3"],
                ratings=[{"score": 5}],
                reviews=[{"text": "Great"}],
                friends=[2, 3],
            ),
            User(
                id=2,
                username="bob",
                country="Canada",
                language="English",
                watched_movies=["m1"],
                ratings=[],
                reviews=[],
                friends=[1],
            ),
            User(
                id=3,
                username="charlie",
                country="USA",
                language="French",
                watched_movies=[],
                ratings=[],
                reviews=[],
                friends=[],
            ),
        ]
        self.analytics = UserAnalytics(self.users)

    def test_user_counts(self):
        """Tests user count and active/inactive metrics."""
        self.assertEqual(self.analytics.get_total_users(), 3)
        self.assertEqual(self.analytics.get_active_users(), 2)
        self.assertEqual(self.analytics.get_inactive_users(), 1)

    def test_average_metrics(self):
        """Tests average friends, watched movies, and ratings."""
        self.assertAlmostEqual(self.analytics.get_average_friends(), 1.0)
        self.assertAlmostEqual(self.analytics.get_average_movies_watched(), 1.33, places=2)

    def test_top_countries_and_languages(self):
        """Tests country and language demographics aggregation."""
        countries = self.analytics.get_top_countries()
        languages = self.analytics.get_top_languages()
        self.assertEqual(countries.get("USA"), 2)
        self.assertEqual(languages.get("English"), 2)


if __name__ == "__main__":
    unittest.main()
