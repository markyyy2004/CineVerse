"""Unit tests for ProfileStatistics module."""

import unittest
from src.models.user import User
from src.user_management.profile_statistics import ProfileStatistics


class TestProfileStatistics(unittest.TestCase):
    """Test suite for ProfileStatistics activity tier and social score calculations."""

    def test_activity_level_tiers(self) -> None:
        """Tests activity level threshold calculation."""
        u1 = User(id=1, username="u1", full_name="User 1", watched_movies=list(range(10)))
        self.assertEqual(ProfileStatistics.calculate_activity_level(u1), "New User")

        u2 = User(id=2, username="u2", full_name="User 2", watched_movies=list(range(50)))
        self.assertEqual(ProfileStatistics.calculate_activity_level(u2), "Casual Viewer")

        u3 = User(id=3, username="u3", full_name="User 3", watched_movies=list(range(120)))
        self.assertEqual(ProfileStatistics.calculate_activity_level(u3), "Movie Buff")

        u4 = User(id=4, username="u4", full_name="User 4", watched_movies=list(range(250)))
        self.assertEqual(ProfileStatistics.calculate_activity_level(u4), "Cinephile")

    def test_social_score_and_summary_dict(self) -> None:
        """Tests social score formula and profile statistics summary dictionary."""
        user = User(
            id=1,
            username="cinemafan",
            full_name="Cinema Fan",
            watched_movies=[1, 2, 3],
            friends=[2, 3],
            joined_communities=[101],
            reviews=[{"id": 1}],
            ratings=[{"rating": 4.0}, {"rating": 5.0}],
        )

        score = ProfileStatistics.calculate_social_score(user)
        # friends (2*2) + communities (1*3) + reviews (1*5) + ratings (2*1) = 4 + 3 + 5 + 2 = 14
        self.assertEqual(score, 14)

        stats = ProfileStatistics.get_profile_statistics(user)
        self.assertEqual(stats["movies_watched"], 3)
        self.assertEqual(stats["friends_count"], 2)
        self.assertEqual(stats["average_rating_given"], 4.5)
        self.assertEqual(stats["social_score"], 14)


if __name__ == "__main__":
    unittest.main()
