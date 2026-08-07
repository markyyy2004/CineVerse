"""Unit tests for CineVerse Analytics Dashboard."""

import time
import unittest
from src.analytics.dashboard import Dashboard
from src.analytics.analytics_engine import AnalyticsEngine
from src.models.user import User
from src.models.movie import Movie
from src.models.community import Community


class TestDashboard(unittest.TestCase):
    """Test suite for BI Dashboard and KPI rendering."""

    def setUp(self):
        """Sets up mock entities and AnalyticsEngine instance."""
        self.users = [User(id=i, username=f"user_{i}") for i in range(1, 100)]
        self.movies = [
            Movie(
                movie_id=f"m_{i}",
                title=f"Movie {i}",
                release_year=2020 + (i % 5),
                duration_minutes=120,
                synopsis="Synopsis",
                director_id="d_1",
                average_rating=4.0 + (i % 10) * 0.1,
                vote_count=100 + i * 5,
            )
            for i in range(1, 50)
        ]
        self.communities = [
            Community(
                community_id=f"c_{i}",
                name=f"Community {i}",
                description="Desc",
                creator_id="1",
                member_count=50 + i * 10,
            )
            for i in range(1, 10)
        ]
        self.engine = AnalyticsEngine(
            users=self.users, movies=self.movies, communities=self.communities
        )
        self.dashboard = Dashboard(self.engine)

    def test_dashboard_text_render(self):
        """Tests that text dashboard renders expected sections and KPI values."""
        text = self.dashboard.render_text_dashboard()
        self.assertIn("CineVerse Dashboard", text)
        self.assertIn("Users", text)
        self.assertIn("Movies", text)
        self.assertIn("Communities", text)
        self.assertIn("Average Rating", text)

    def test_dashboard_performance_under_two_seconds(self):
        """Verifies dashboard load time requirement (< 2 seconds)."""
        start = time.time()
        self.dashboard.get_dashboard_data()
        elapsed = time.time() - start
        self.assertLess(elapsed, 2.0, f"Dashboard load time ({elapsed:.4f}s) exceeded 2 seconds!")


if __name__ == "__main__":
    unittest.main()
