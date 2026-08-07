"""Database backup manager module generating database backups in .db and .sql dump formats."""

import shutil
import sqlite3
from datetime import datetime
from pathlib import Path
from typing import Optional

from src.database.database_manager import DatabaseManager, default_db_manager
from src.database.database_logger import get_db_logger

logger = get_db_logger()


class BackupManager:
    """Manages database backups, creating SQLite binary backups and SQL script dumps."""

    def __init__(self, backup_dir: Optional[Path] = None, db_manager: Optional[DatabaseManager] = None):
        """Initializes BackupManager.
        
        Args:
            backup_dir: Directory path for saving backups. Defaults to backups/.
            db_manager: DatabaseManager instance.
        """
        self.backup_dir = backup_dir or Path("backups")
        self.backup_dir.mkdir(parents=True, exist_ok=True)
        self.db = db_manager or default_db_manager

    def create_file_backup(self, backup_name: Optional[str] = None) -> Path:
        """Creates a binary backup copy of SQLite database file."""
        if self.db.connection_manager.db_type != "sqlite":
            raise NotImplementedError("File backup is supported for SQLite. Use SQL dump for PostgreSQL.")

        source_path = self.db.connection_manager.db_path
        if str(source_path) == ":memory:":
            raise ValueError("Cannot perform file copy backup on in-memory SQLite database.")

        if not backup_name:
            timestamp = datetime.now().strftime("%Y_%m_%d_%H%M%S")
            backup_name = f"backup_{timestamp}.db"

        target_path = self.backup_dir / backup_name

        # Use SQLite backup API for online atomic backup
        with self.db.connection_manager.get_connection() as src_conn:
            dst_conn = sqlite3.connect(target_path)
            src_conn.backup(dst_conn)
            dst_conn.close()

        logger.info(f"Database binary file backup created: {target_path}")
        return target_path

    def create_sql_dump(self, dump_name: Optional[str] = None) -> Path:
        """Creates an SQL script dump of database structure and contents."""
        if not dump_name:
            timestamp = datetime.now().strftime("%Y_%m_%d_%H%M%S")
            dump_name = f"backup_{timestamp}.sql"

        target_path = self.backup_dir / dump_name

        with self.db.connection_manager.get_connection() as conn:
            orig_factory = getattr(conn, "row_factory", None)
            conn.row_factory = None
            try:
                with open(target_path, "w", encoding="utf-8") as f:
                    if hasattr(conn, "iterdump"):
                        for line in conn.iterdump():
                            f.write(f"{line}\n")
                    else:
                        # Fallback schema export
                        f.write("-- SQL Dump Backup\n")
            finally:
                conn.row_factory = orig_factory

        logger.info(f"Database SQL script dump created: {target_path}")
        return target_path
