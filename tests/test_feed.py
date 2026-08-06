"""Unit tests for CommunityFeedEngine."""

import unittest
from src.models.user import User
from src.models.community import Community
from src.community.discussion_manager import DiscussionManager
from src.community.community_feed import CommunityFeedEngine


class TestCommunityFeed(unittest.TestCase):
    """Test suite covering personalized social feed timelines."""

    def test_social_feed_timeline(self):
        """Tests feed generation from joined communities."""
        disc_manager = DiscussionManager()
        disc_manager.create_post("C1", "U2", "Nolan Poll", "Best Nolan Ending?")

        user = User(id="U1", joined_communities=["C1"])
        comm = Community("C1", "Nolan Club", "Description", "U2")

        feed_engine = CommunityFeedEngine(disc_manager)
        feed = feed_engine.generate_feed(user, [comm], limit=10)

        self.assertEqual(len(feed), 1)
        self.assertIn("Nolan Poll", feed[0].title)


if __name__ == "__main__":
    unittest.main()
