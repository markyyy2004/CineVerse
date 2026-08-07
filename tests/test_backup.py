"""Unit tests for BackupManager and RestoreManager."""

import unittest
import shutil
from pathlib import Path
from src.database.connection import DatabaseConnection
from src.database.database_manager import DatabaseManager
from src.database.migrations import MigrationManager
from src.database.backup_manager import BackupManager
from src.database.restore_manager import RestoreManager


class TestBackup(unittest.TestCase):
    """Test suite for database backup and restore operations."""

    def setUp(self):
        """Sets up temporary database file and backup directory."""
        self.test_dir = Path("tests/scratch_db")
        self.test_dir.mkdir(parents=True, exist_ok=True)
        self.db_path = self.test_dir / "test_cineverse.db"

        self.conn_mgr = DatabaseConnection(db_type="sqlite", db_path=self.db_path)
        self.db = DatabaseManager(self.conn_mgr)
        self.migration_mgr = MigrationManager(self.db)
        self.migration_mgr.run_migrations()

        self.backup_mgr = BackupManager(backup_dir=self.test_dir, db_manager=self.db)
        self.restore_mgr = RestoreManager(db_manager=self.db)

    def tearDown(self):
        """Cleans up test files."""
        if self.test_dir.exists():
            shutil.rmtree(self.test_dir, ignore_errors=True)

    def test_file_backup_and_restore(self):
        """Tests binary file backup and restore."""
        self.db.execute_query("INSERT INTO genres (id, name) VALUES ('g1', 'Action');")
        
        backup_file = self.backup_mgr.create_file_backup("backup_test.db")
        self.assertTrue(backup_file.exists())

        # Modify database state
        self.db.execute_query("DELETE FROM genres WHERE id = 'g1';")
        self.assertIsNone(self.db.fetch_one("SELECT * FROM genres WHERE id = 'g1';"))

        # Restore from backup
        restored = self.restore_mgr.restore_from_file_backup(backup_file)
        self.assertTrue(restored)

        row = self.db.fetch_one("SELECT * FROM genres WHERE id = 'g1';")
        self.assertIsNotNone(row)
        self.assertEqual(row["name"], "Action")

    def test_sql_dump_backup(self):
        """Tests SQL dump creation."""
        dump_file = self.backup_mgr.create_sql_dump("dump_test.sql")
        self.assertTrue(dump_file.exists())


if __name__ == "__main__":
    unittest.main()
