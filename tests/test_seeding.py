"""Unit tests for DatabaseSeeder."""

import unittest
from pathlib import Path
from src.database.connection import DatabaseConnection
from src.database.database_manager import DatabaseManager
from src.database.seed_database import DatabaseSeeder


class TestSeeding(unittest.TestCase):
    """Test suite for database seeding."""

    def setUp(self):
        """Sets up in-memory database."""
        self.conn_mgr = DatabaseConnection(db_type="sqlite", db_path=":memory:")
        self.db = DatabaseManager(self.conn_mgr)
        self.seeder = DatabaseSeeder(data_dir=Path("data/cleaned"), db_manager=self.db)

    def test_database_seeder_run(self):
        """Tests database seeder populates tables."""
        summary = self.seeder.seed_all(max_items=10)
        self.assertIn("users", summary)
        self.assertIn("movies", summary)
        
        users_count = self.db.fetch_one("SELECT COUNT(*) AS cnt FROM users;")["cnt"]
        self.assertGreater(users_count, 0)


if __name__ == "__main__":
    unittest.main()
