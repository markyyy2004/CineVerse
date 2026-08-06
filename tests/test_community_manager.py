"""Unit tests for CommunityManager CRUD operations and membership."""

import unittest
from src.models.community import Community
from src.community.community_manager import CommunityManager


class TestCommunityManager(unittest.TestCase):
    """Test suite covering CommunityManager CRUD operations."""

    def test_create_and_join_community(self):
        """Tests community creation and user join/leave workflow."""
        manager = CommunityManager()
        comm = manager.create_community(
            name="Marvel Fans",
            description="All MCU discussions",
            creator_id="U1",
            category="Marvel",
        )
        self.assertEqual(comm.name, "Marvel Fans")
        self.assertIn("U1", comm.admins)

        joined = manager.join_community(comm.community_id, "U2")
        self.assertTrue(joined)
        self.assertIn("U2", manager.get_members(comm.community_id))

        left = manager.leave_community(comm.community_id, "U2")
        self.assertTrue(left)
        self.assertNotIn("U2", manager.get_members(comm.community_id))


if __name__ == "__main__":
    unittest.main()
