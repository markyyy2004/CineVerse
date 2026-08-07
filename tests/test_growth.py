"""Unit tests for GrowthAnalytics module."""

import unittest
from src.analytics.growth_analytics import GrowthAnalytics
from src.models.user import User
from src.models.community import Community


class TestGrowth(unittest.TestCase):
    """Test suite for GrowthAnalytics."""

    def setUp(self):
        """Sets up mock users and communities with join dates."""
        self.users = [
            User(id=1, username="u1", join_date="2026-08-05"),
            User(id=2, username="u2", join_date="2026-08-06"),
            User(id=3, username="u3", join_date="2026-01-01"),
        ]
        self.communities = [
            Community(community_id="c1", name="Comm 1", description="Desc", creator_id="1", created_date="2026-08-05"),
        ]
        self.analytics = GrowthAnalytics(users=self.users, communities=self.communities)

    def test_growth_summary(self):
        """Tests growth trajectory calculations."""
        summary = self.analytics.get_growth_summary()
        self.assertIn("new_users_7d", summary)
        self.assertIn("daily_growth_percent", summary)
        self.assertIn("weekly_growth_percent", summary)
        self.assertIn("monthly_growth_percent", summary)


if __name__ == "__main__":
    unittest.main()
