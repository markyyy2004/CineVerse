"""Unit tests for DatabaseConnection and DatabaseManager."""

import unittest
from src.database.connection import DatabaseConnection
from src.database.database_manager import DatabaseManager


class TestConnection(unittest.TestCase):
    """Test suite for DatabaseConnection."""

    def setUp(self):
        """Sets up in-memory SQLite connection manager."""
        self.conn_mgr = DatabaseConnection(db_type="sqlite", db_path=":memory:")
        self.db = DatabaseManager(self.conn_mgr)

    def test_connection_and_health_check(self):
        """Tests that in-memory connection opens and passes health check."""
        self.assertTrue(self.db.health_check())

    def test_execute_query(self):
        """Tests simple query execution."""
        self.db.execute_query("CREATE TABLE test_table (id INT, name TEXT);")
        res = self.db.execute_query("INSERT INTO test_table VALUES (1, 'Test');")
        row = self.db.fetch_one("SELECT * FROM test_table WHERE id = 1;")
        self.assertIsNotNone(row)
        self.assertEqual(row.get("name"), "Test")


if __name__ == "__main__":
    unittest.main()
