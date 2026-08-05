"""Unit tests for ProfileService social actions."""

import shutil
import tempfile
import unittest
from pathlib import Path

from src.user_management.profile_manager import ProfileManager
from src.user_management.profile_service import ProfileService


class TestProfileService(unittest.TestCase):
    """Test suite for ProfileService business logic."""

    def setUp(self) -> None:
        self.test_dir = Path(tempfile.mkdtemp())
        self.manager = ProfileManager(data_dir=self.test_dir, auto_load=False)
        self.service = ProfileService(manager=self.manager)

        self.u1 = self.manager.create_profile(username="user1", full_name="User One", age=20)
        self.u2 = self.manager.create_profile(username="user2", full_name="User Two", age=22)

    def tearDown(self) -> None:
        shutil.rmtree(self.test_dir)

    def test_add_and_remove_friend(self) -> None:
        """Tests bi-directional friendship addition and removal."""
        u1, u2 = self.service.add_friend(self.u1.id, self.u2.id)
        self.assertIn(self.u2.id, u1.friends)
        self.assertIn(self.u1.id, u2.friends)

        u1_rem, u2_rem = self.service.remove_friend(self.u1.id, self.u2.id)
        self.assertNotIn(self.u2.id, u1_rem.friends)
        self.assertNotIn(self.u1.id, u2_rem.friends)

    def test_watch_history_and_watchlist(self) -> None:
        """Tests adding to watchlist and moving to watched history."""
        self.service.add_to_watchlist(self.u1.id, movie_id=101)
        self.assertIn(101, self.u1.watchlist)

        self.service.add_movie_to_watch_history(self.u1.id, movie_id=101)
        self.assertIn(101, self.u1.watched_movies)
        self.assertNotIn(101, self.u1.watchlist)

    def test_community_join_and_leave(self) -> None:
        """Tests community join and leave operations."""
        self.service.join_community(self.u1.id, community_id=401)
        self.assertIn(401, self.u1.joined_communities)

        self.service.leave_community(self.u1.id, community_id=401)
        self.assertNotIn(401, self.u1.joined_communities)

    def test_rate_movie_and_write_review(self) -> None:
        """Tests rating and reviewing movies."""
        self.service.rate_movie(self.u1.id, movie_id=101, score=4.5)
        self.assertEqual(len(self.u1.ratings), 1)
        self.assertEqual(self.u1.ratings[0]["rating"], 4.5)

        self.service.write_review(self.u1.id, movie_id=101, review_text="Masterpiece film!", rating=5.0)
        self.assertEqual(len(self.u1.reviews), 1)
        self.assertEqual(self.u1.reviews[0]["review"], "Masterpiece film!")


if __name__ == "__main__":
    unittest.main()
