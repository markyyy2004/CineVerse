"""Unit tests for Search REST APIs."""

import unittest
from fastapi.testclient import TestClient
from src.api.app import app

client = TestClient(app)


class TestSearchAPI(unittest.TestCase):
    """Test suite for search endpoints."""

    def test_universal_search(self):
        """Tests GET /api/v1/search?query=Inception."""
        res = client.get("/api/v1/search?query=Inception")
        self.assertEqual(res.status_code, 200)
        data = res.json()
        self.assertTrue(data["success"])
        self.assertIn("movies", data["data"])


if __name__ == "__main__":
    unittest.main()
