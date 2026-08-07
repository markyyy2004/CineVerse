"""Unit tests for Analytics REST APIs."""

import unittest
from fastapi.testclient import TestClient
from src.api.app import app

client = TestClient(app)


class TestAnalyticsAPI(unittest.TestCase):
    """Test suite for analytics endpoints."""

    def test_dashboard_analytics(self):
        """Tests GET /api/v1/analytics/dashboard."""
        res = client.get("/api/v1/analytics/dashboard")
        self.assertEqual(res.status_code, 200)
        data = res.json()
        self.assertTrue(data["success"])
        self.assertIn("total_users", data["data"])


if __name__ == "__main__":
    unittest.main()
