"""Transaction manager for executing atomic multi-step database transactions with rollback capability."""

from contextlib import contextmanager
from typing import Any, Generator, Optional
from src.database.connection import DatabaseConnection, default_connection_manager
from src.database.database_logger import get_db_logger

logger = get_db_logger()


class TransactionManager:
    """Provides atomic transaction context management with automatic commit and rollback."""

    def __init__(self, connection_manager: Optional[DatabaseConnection] = None):
        """Initializes TransactionManager.
        
        Args:
            connection_manager: DatabaseConnection instance or default.
        """
        self.connection_manager = connection_manager or default_connection_manager

    @contextmanager
    def transaction(self) -> Generator[Any, None, None]:
        """Yields an active connection within a transaction boundary.
        
        Commits on successful completion; automatically performs rollback on any error.
        """
        conn = self.connection_manager.create_connection()
        try:
            logger.debug("Transaction started.")
            yield conn
            conn.commit()
            logger.info("Transaction Committed successfully.")
        except Exception as e:
            conn.rollback()
            logger.error(f"Transaction Error! Rolled back: {e}")
            raise e
        finally:
            if str(self.connection_manager.db_path) != ":memory:":
                try:
                    conn.close()
                except Exception:
                    pass


# Default transaction manager instance
default_transaction_manager = TransactionManager()
