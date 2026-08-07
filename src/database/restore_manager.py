"""Database restore manager module for restoring database state from backups."""

import shutil
import sqlite3
from pathlib import Path
from typing import Optional

from src.database.database_manager import DatabaseManager, default_db_manager
from src.database.database_logger import get_db_logger

logger = get_db_logger()


class RestoreManager:
    """Restores database tables and records from binary backups or SQL script dump files."""

    def __init__(self, db_manager: Optional[DatabaseManager] = None):
        """Initializes RestoreManager."""
        self.db = db_manager or default_db_manager

    def restore_from_file_backup(self, backup_file_path: Path) -> bool:
        """Restores SQLite database from binary backup file."""
        if not backup_file_path.exists():
            raise FileNotFoundError(f"Backup file not found: {backup_file_path}")

        target_path = self.db.connection_manager.db_path
        if str(target_path) == ":memory:":
            raise ValueError("Cannot restore file backup into an in-memory SQLite database.")

        dst_conn = sqlite3.connect(target_path)
        src_conn = sqlite3.connect(backup_file_path)
        src_conn.backup(dst_conn)
        src_conn.close()
        dst_conn.close()

        logger.info(f"Database restored successfully from file: {backup_file_path}")
        return True

    def restore_from_sql_dump(self, dump_file_path: Path) -> bool:
        """Restores database by executing an SQL dump script."""
        if not dump_file_path.exists():
            raise FileNotFoundError(f"SQL dump file not found: {dump_file_path}")

        with open(dump_file_path, "r", encoding="utf-8") as f:
            sql_script = f.read()

        self.db.execute_script(sql_script)
        logger.info(f"Database restored successfully from SQL dump: {dump_file_path}")
        return True
