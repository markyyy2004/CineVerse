"""Unit tests for Repository Pattern CRUD operations."""

import unittest
from src.database.connection import DatabaseConnection
from src.database.database_manager import DatabaseManager
from src.database.migrations import MigrationManager
from src.database.repository import (
    UserRepository,
    MovieRepository,
    RatingRepository,
    ReviewRepository,
    CommunityRepository,
)


class TestRepository(unittest.TestCase):
    """Test suite for repositories."""

    def setUp(self):
        """Sets up in-memory database with migrations."""
        self.conn_mgr = DatabaseConnection(db_type="sqlite", db_path=":memory:")
        self.db = DatabaseManager(self.conn_mgr)
        self.migration_mgr = MigrationManager(self.db)
        self.migration_mgr.run_migrations()

        self.user_repo = UserRepository(self.db)
        self.movie_repo = MovieRepository(self.db)
        self.rating_repo = RatingRepository(self.db)
        self.review_repo = ReviewRepository(self.db)
        self.comm_repo = CommunityRepository(self.db)

    def test_user_repository_crud(self):
        """Tests UserRepository create, get_by_id, update, exists, count, delete."""
        user_data = {
            "id": "u1",
            "username": "alice",
            "full_name": "Alice Smith",
            "age": 28,
            "bio": "Movie lover",
            "activity_level": "Active",
            "social_score": 150,
        }
        # Create
        self.user_repo.create(user_data)
        self.assertTrue(self.user_repo.exists("u1"))
        self.assertEqual(self.user_repo.count(), 1)

        # Read
        u = self.user_repo.get_by_id("u1")
        self.assertIsNotNone(u)
        self.assertEqual(u["username"], "alice")

        # Update
        updated = self.user_repo.update("u1", {"full_name": "Alice Cooper"})
        self.assertTrue(updated)
        u2 = self.user_repo.get_by_id("u1")
        self.assertEqual(u2["full_name"], "Alice Cooper")

        # Delete
        deleted = self.user_repo.delete("u1")
        self.assertTrue(deleted)
        self.assertFalse(self.user_repo.exists("u1"))

    def test_movie_repository_top_rated(self):
        """Tests MovieRepository get_top_rated."""
        self.movie_repo.create({"id": "m1", "title": "Inception", "release_year": 2010, "average_rating": 4.8, "vote_count": 500})
        self.movie_repo.create({"id": "m2", "title": "Low Movie", "release_year": 2015, "average_rating": 2.0, "vote_count": 50})

        top = self.movie_repo.get_top_rated(limit=1)
        self.assertEqual(len(top), 1)
        self.assertEqual(top[0]["title"], "Inception")


if __name__ == "__main__":
    unittest.main()
