"""Unit tests for AnalyticsEngine interface."""

import unittest
from src.analytics.engine import AnalyticsEngine


class TestAnalyticsEngine(unittest.TestCase):
    """Test suite for AnalyticsEngine class."""

    def test_analytics_engine_interface(self):
        """Test analytics engine stub methods return empty structures in Phase 1."""
        engine = AnalyticsEngine()
        self.assertEqual(engine.get_trending_movies(), [])
        self.assertEqual(engine.get_most_active_users(), [])
        self.assertEqual(engine.get_genre_demographics(), {})


if __name__ == "__main__":
    unittest.main()

