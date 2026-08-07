"""Unit tests for User REST APIs."""

import unittest
from fastapi.testclient import TestClient
from src.api.app import app
from src.database.connection import default_connection_manager
from src.database.database_manager import default_db_manager
from src.database.migrations import MigrationManager
from src.database.repository import UserRepository

client = TestClient(app)


class TestUsersAPI(unittest.TestCase):
    """Test suite for user endpoints."""

    @classmethod
    def setUpClass(cls):
        """Sets up mock user data."""
        default_connection_manager.db_path = ":memory:"
        MigrationManager(default_db_manager).run_migrations()
        repo = UserRepository(default_db_manager)
        repo.create({"id": "u_test_1", "username": "tony", "full_name": "Tony Stark", "age": 35})

    def test_list_users(self):
        """Tests GET /api/v1/users."""
        res = client.get("/api/v1/users")
        self.assertEqual(res.status_code, 200)
        self.assertTrue(res.json()["success"])

    def test_get_user_by_id(self):
        """Tests GET /api/v1/users/{id}."""
        res = client.get("/api/v1/users/u_test_1")
        self.assertEqual(res.status_code, 200)
        self.assertEqual(res.json()["data"]["username"], "tony")


if __name__ == "__main__":
    unittest.main()
