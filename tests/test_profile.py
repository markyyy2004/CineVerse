"""Unit tests for ProfileManager CRUD operations and search methods."""

import shutil
import tempfile
import unittest
from pathlib import Path

from src.models.user import User
from src.user_management.profile_manager import ProfileManager
from src.user_management.profile_utils import (
    DuplicateUserError,
    ProfileNotFoundError,
)


class TestProfileManager(unittest.TestCase):
    """Test suite for ProfileManager operations."""

    def setUp(self) -> None:
        self.test_dir = Path(tempfile.mkdtemp())
        self.manager = ProfileManager(data_dir=self.test_dir, auto_load=False)

    def tearDown(self) -> None:
        shutil.rmtree(self.test_dir)

    def test_create_and_load_profile(self) -> None:
        """Tests profile creation and loading by ID or handle."""
        user = self.manager.create_profile(
            username="stark_tony",
            full_name="Tony Stark",
            age=35,
            bio="I am Iron Man.",
            country="USA",
        )
        self.assertEqual(user.username, "stark_tony")
        self.assertEqual(user.full_name, "Tony Stark")

        loaded_by_id = self.manager.load_profile(user.id)
        self.assertEqual(loaded_by_id.username, "stark_tony")

        loaded_by_handle = self.manager.load_profile("stark_tony")
        self.assertEqual(loaded_by_handle.id, user.id)

    def test_create_duplicate_username_raises_error(self) -> None:
        """Tests that creating a profile with a duplicate username raises DuplicateUserError."""
        self.manager.create_profile(username="dup_user", full_name="User One", age=20)
        with self.assertRaises(DuplicateUserError):
            self.manager.create_profile(username="dup_user", full_name="User Two", age=22)

    def test_update_profile(self) -> None:
        """Tests updating user profile attributes."""
        user = self.manager.create_profile(username="banner_bruce", full_name="Bruce Banner", age=40)
        updated = self.manager.update_profile(user.id, bio="Hulk smash!", age=41)
        self.assertEqual(updated.bio, "Hulk smash!")
        self.assertEqual(updated.age, 41)

    def test_delete_profile(self) -> None:
        """Tests deleting a profile."""
        user = self.manager.create_profile(username="temp_user", full_name="Temp User", age=30)
        self.assertTrue(self.manager.delete_profile(user.id))
        with self.assertRaises(ProfileNotFoundError):
            self.manager.load_profile(user.id)

    def test_find_and_search_users(self) -> None:
        """Tests search and find routines."""
        u1 = self.manager.create_profile(username="thor_odinson", full_name="Thor Odinson", country="Asgard")
        u2 = self.manager.create_profile(username="loki_god", full_name="Loki Laufeyson", country="Asgard")

        results = self.manager.find_users("thor")
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0].username, "thor_odinson")

        asgardians = self.manager.search_users("country", "Asgard")
        self.assertEqual(len(asgardians), 2)


if __name__ == "__main__":
    unittest.main()
