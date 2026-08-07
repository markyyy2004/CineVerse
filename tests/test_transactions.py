"""Unit tests for TransactionManager."""

import unittest
from src.database.connection import DatabaseConnection
from src.database.database_manager import DatabaseManager
from src.database.migrations import MigrationManager
from src.database.transaction_manager import TransactionManager


class TestTransactions(unittest.TestCase):
    """Test suite for transaction management."""

    def setUp(self):
        """Sets up in-memory database."""
        self.conn_mgr = DatabaseConnection(db_type="sqlite", db_path=":memory:")
        self.db = DatabaseManager(self.conn_mgr)
        self.migration_mgr = MigrationManager(self.db)
        self.migration_mgr.run_migrations()
        self.tx_mgr = TransactionManager(self.conn_mgr)

    def test_transaction_commit(self):
        """Tests successful atomic multi-step transaction commit."""
        with self.tx_mgr.transaction() as conn:
            cursor = conn.cursor()
            cursor.execute("INSERT INTO users (id, username, full_name) VALUES ('u10', 'user10', 'User Ten');")
            cursor.execute("INSERT INTO movies (id, title) VALUES ('m10', 'Movie Ten');")
            cursor.execute("INSERT INTO ratings (id, user_id, movie_id, score) VALUES ('r10', 'u10', 'm10', 5.0);")

        u = self.db.fetch_one("SELECT * FROM users WHERE id = 'u10';")
        r = self.db.fetch_one("SELECT * FROM ratings WHERE id = 'r10';")
        self.assertIsNotNone(u)
        self.assertIsNotNone(r)

    def test_transaction_rollback_on_error(self):
        """Tests automatic rollback when an exception occurs inside transaction block."""
        try:
            with self.tx_mgr.transaction() as conn:
                cursor = conn.cursor()
                cursor.execute("INSERT INTO users (id, username, full_name) VALUES ('u20', 'user20', 'User Twenty');")
                # Intentional error: duplicate primary key or non-existent FK column constraint failure
                raise RuntimeError("Simulated transaction error")
        except RuntimeError:
            pass

        u = self.db.fetch_one("SELECT * FROM users WHERE id = 'u20';")
        self.assertIsNone(u, "User insertion should have been rolled back!")


if __name__ == "__main__":
    unittest.main()
