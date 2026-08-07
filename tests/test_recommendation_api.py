"""Unit tests for Recommendation REST APIs."""

import unittest
from fastapi.testclient import TestClient
from src.api.app import app

client = TestClient(app)


class TestRecommendationAPI(unittest.TestCase):
    """Test suite for recommendation endpoints."""

    def test_movie_recommendations(self):
        """Tests GET /api/v1/recommendations/movies/1."""
        res = client.get("/api/v1/recommendations/movies/1")
        self.assertEqual(res.status_code, 200)
        self.assertTrue(res.json()["success"])

    def test_friend_recommendations(self):
        """Tests GET /api/v1/recommendations/friends/1."""
        res = client.get("/api/v1/recommendations/friends/1")
        self.assertEqual(res.status_code, 200)
        self.assertTrue(res.json()["success"])


if __name__ == "__main__":
    unittest.main()
