"""Database connection provider and pooling mechanism supporting SQLite and PostgreSQL engines."""

import sqlite3
from contextlib import contextmanager
from pathlib import Path
from typing import Any, Generator, Optional, Union

from src.database.database_logger import get_db_logger
from src.database.database_utils import dict_factory

logger = get_db_logger()


class DatabaseConnection:
    """Manages database connections, configuration, and engine abstraction for SQLite and PostgreSQL."""

    def __init__(
        self,
        db_type: str = "sqlite",
        db_path: Optional[Union[str, Path]] = None,
        host: str = "localhost",
        port: int = 5432,
        user: str = "postgres",
        password: str = "",
        database: str = "cineverse",
    ):
        """Initializes DatabaseConnection configuration.
        
        Args:
            db_type: 'sqlite' or 'postgres'/'postgresql'.
            db_path: Path to SQLite database file. Defaults to data/cineverse.db.
            host: PostgreSQL host address.
            port: PostgreSQL port.
            user: PostgreSQL username.
            password: PostgreSQL password.
            database: PostgreSQL database name.
        """
        self.db_type = db_type.lower()
        self.db_path: Union[Path, str]
        if db_path is None:
            self.db_path = Path("data/cineverse.db")
        else:
            self.db_path = str(db_path) if str(db_path) == ":memory:" else Path(db_path)

        self.host = host
        self.port = port
        self.user = user
        self.password = password
        self.database = database
        self._in_memory_conn: Optional[sqlite3.Connection] = None

        if self.db_type == "sqlite" and isinstance(self.db_path, Path):
            self.db_path.parent.mkdir(parents=True, exist_ok=True)

    def create_connection(self) -> Any:
        """Creates and returns a raw database connection object."""
        if self.db_type in ("sqlite", "sqlite3"):
            if str(self.db_path) == ":memory:":
                if self._in_memory_conn is None:
                    self._in_memory_conn = sqlite3.connect(":memory:", check_same_thread=False)
                    self._in_memory_conn.row_factory = dict_factory
                    self._in_memory_conn.execute("PRAGMA foreign_keys = ON;")
                return self._in_memory_conn

            target = str(self.db_path)
            conn = sqlite3.connect(target, check_same_thread=False)
            conn.row_factory = dict_factory
            # Enable Foreign Key constraints in SQLite
            conn.execute("PRAGMA foreign_keys = ON;")
            conn.execute("PRAGMA journal_mode = WAL;")
            logger.debug(f"Connection opened to SQLite DB: {target}")
            return conn
        elif self.db_type in ("postgres", "postgresql"):
            try:
                import psycopg2  # type: ignore
                import psycopg2.extras  # type: ignore

                conn = psycopg2.connect(
                    host=self.host,
                    port=self.port,
                    user=self.user,
                    password=self.password,
                    dbname=self.database,
                    cursor_factory=psycopg2.extras.RealDictCursor,
                )
                logger.debug(f"Connection opened to PostgreSQL DB: {self.database}@{self.host}")
                return conn
            except ImportError:
                raise ImportError(
                    "psycopg2 package is required for PostgreSQL connections. "
                    "Install it via `pip install psycopg2-binary`."
                )
        else:
            raise ValueError(f"Unsupported database engine type: '{self.db_type}'")

    @contextmanager
    def get_connection(self) -> Generator[Any, None, None]:
        """Context manager yielding an active database connection and handling close logic."""
        conn = self.create_connection()
        try:
            yield conn
        finally:
            # Do not close persistent connection for in-memory databases
            if str(self.db_path) != ":memory:":
                try:
                    conn.close()
                    logger.debug("Database connection closed.")
                except Exception as e:
                    logger.error(f"Error closing connection: {e}")


# Default global connection manager instance
default_connection_manager = DatabaseConnection()
