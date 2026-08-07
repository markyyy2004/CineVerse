"""Unit tests for Movie REST APIs."""

import unittest
from fastapi.testclient import TestClient
from src.api.app import app
from src.database.connection import default_connection_manager
from src.database.database_manager import default_db_manager
from src.database.migrations import MigrationManager
from src.database.repository import MovieRepository

client = TestClient(app)


class TestMoviesAPI(unittest.TestCase):
    """Test suite for movie endpoints."""

    @classmethod
    def setUpClass(cls):
        """Sets up mock data."""
        default_connection_manager.db_path = ":memory:"
        MigrationManager(default_db_manager).run_migrations()
        repo = MovieRepository(default_db_manager)
        repo.create({
            "id": "m_test_1",
            "title": "Interstellar",
            "release_year": 2014,
            "duration_minutes": 169,
            "synopsis": "Epic sci fi",
            "average_rating": 4.9,
            "vote_count": 1000,
        })

    def test_list_movies(self):
        """Tests GET /api/v1/movies."""
        res = client.get("/api/v1/movies?page=1&limit=10")
        self.assertEqual(res.status_code, 200)
        data = res.json()
        self.assertTrue(data["success"])
        self.assertIsNotNone(data["pagination"])

    def test_get_movie_by_id(self):
        """Tests GET /api/v1/movies/{id}."""
        res = client.get("/api/v1/movies/m_test_1")
        self.assertEqual(res.status_code, 200)
        movie = res.json()["data"]
        self.assertEqual(movie["title"], "Interstellar")


if __name__ == "__main__":
    unittest.main()
