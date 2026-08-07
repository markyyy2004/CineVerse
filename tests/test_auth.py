"""Unit tests for Authentication REST APIs."""

import unittest
from fastapi.testclient import TestClient
from src.api.app import app
from src.database.connection import default_connection_manager
from src.database.database_manager import default_db_manager
from src.database.migrations import MigrationManager

client = TestClient(app)


class TestAuthAPI(unittest.TestCase):
    """Test suite for authentication endpoints."""

    @classmethod
    def setUpClass(cls):
        """Sets up database schema for testing."""
        default_connection_manager.db_path = ":memory:"
        MigrationManager(default_db_manager).run_migrations()

    def test_health_endpoint(self):
        """Tests GET /api/v1/health."""
        res = client.get("/api/v1/health")
        self.assertEqual(res.status_code, 200)
        data = res.json()
        self.assertTrue(data["success"])
        self.assertEqual(data["data"]["status"], "healthy")

    def test_register_and_login(self):
        """Tests POST /api/v1/auth/register and POST /api/v1/auth/login."""
        reg_payload = {
            "username": "api_user_test",
            "password": "secure_password_123",
            "full_name": "API Test User",
            "email": "test@example.com",
        }
        res_reg = client.post("/api/v1/auth/register", json=reg_payload)
        self.assertEqual(res_reg.status_code, 200)
        self.assertTrue(res_reg.json()["success"])

        login_payload = {
            "username": "api_user_test",
            "password": "secure_password_123",
        }
        res_login = client.post("/api/v1/auth/login", json=login_payload)
        self.assertEqual(res_login.status_code, 200)
        tokens = res_login.json()["data"]
        self.assertIn("access_token", tokens)


if __name__ == "__main__":
    unittest.main()
