"""High-level Database Manager interface for executing SQL queries, scripts, and batch operations."""

import time
from typing import Any, Dict, List, Optional, Tuple, Union

from src.database.connection import DatabaseConnection, default_connection_manager
from src.database.database_logger import get_db_logger

logger = get_db_logger()


class DatabaseManager:
    """Provides high-level database operations, query execution, script running, and health checks."""

    def __init__(self, connection_manager: Optional[DatabaseConnection] = None):
        """Initializes DatabaseManager.
        
        Args:
            connection_manager: DatabaseConnection instance or default.
        """
        self.connection_manager = connection_manager or default_connection_manager

    def execute_query(self, sql: str, params: Union[Tuple[Any, ...], List[Any]] = ()) -> int:
        """Executes INSERT, UPDATE, or DELETE query and returns affected row count or last rowid."""
        start_time = time.time()
        with self.connection_manager.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(sql, params)
            conn.commit()
            affected = cursor.rowcount
            last_id = getattr(cursor, "lastrowid", None)
            exec_time_ms = (time.time() - start_time) * 1000.0
            logger.debug(f"Executed SQL in {exec_time_ms:.2f}ms | Affected: {affected}")
            return last_id if last_id else affected

    def fetch_one(self, sql: str, params: Union[Tuple[Any, ...], List[Any]] = ()) -> Optional[Dict[str, Any]]:
        """Executes SELECT query and returns a single row as a dictionary or None."""
        with self.connection_manager.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(sql, params)
            row = cursor.fetchone()
            if row is None:
                return None
            return dict(row) if not isinstance(row, dict) else row

    def fetch_all(self, sql: str, params: Union[Tuple[Any, ...], List[Any]] = ()) -> List[Dict[str, Any]]:
        """Executes SELECT query and returns all matching rows as a list of dictionaries."""
        with self.connection_manager.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(sql, params)
            rows = cursor.fetchall()
            return [dict(r) if not isinstance(r, dict) else r for r in rows]

    def execute_script(self, sql_script: str) -> None:
        """Executes a multi-statement DDL/DML SQL script."""
        with self.connection_manager.get_connection() as conn:
            cursor = conn.cursor()
            if hasattr(cursor, "executescript"):
                cursor.executescript(sql_script)
            else:
                for statement in sql_script.split(";"):
                    stmt = statement.strip()
                    if stmt:
                        cursor.execute(stmt)
            conn.commit()
            logger.info("Executed SQL script successfully.")

    def execute_batch(self, sql: str, params_list: List[Union[Tuple[Any, ...], List[Any]]]) -> int:
        """Executes a single SQL query repeatedly with a list of parameter tuples (batch insert)."""
        start_time = time.time()
        with self.connection_manager.get_connection() as conn:
            cursor = conn.cursor()
            cursor.executemany(sql, params_list)
            conn.commit()
            affected = cursor.rowcount
            exec_time_ms = (time.time() - start_time) * 1000.0
            logger.info(f"Batch executed {len(params_list)} items in {exec_time_ms:.2f}ms")
            return affected

    def health_check(self) -> bool:
        """Verifies database connectivity."""
        try:
            res = self.fetch_one("SELECT 1 AS alive;")
            return res is not None and res.get("alive") == 1
        except Exception as e:
            logger.error(f"Database health check failed: {e}")
            return False


# Global default database manager instance
default_db_manager = DatabaseManager()
