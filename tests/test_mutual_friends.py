"""Unit tests for MutualFriendsCalculator."""

import unittest
from src.models.user import User
from src.recommendation.mutual_friends import MutualFriendsCalculator


class TestMutualFriends(unittest.TestCase):
    """Test suite covering mutual friends calculation."""

    def test_mutual_friends_intersection(self):
        """Tests set intersection of mutual friends."""
        u1 = User(id="1", friends=["10", "20", "30"])
        u2 = User(id="2", friends=["20", "30", "40"])

        mutual = MutualFriendsCalculator.calculate_mutual_friends(u1, u2)
        self.assertEqual(mutual, {"20", "30"})


if __name__ == "__main__":
    unittest.main()
