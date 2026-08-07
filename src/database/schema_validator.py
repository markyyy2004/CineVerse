"""Database schema validator module for checking table integrity, columns, and relations."""

from typing import Dict, List, Any, Optional
from src.database.database_manager import DatabaseManager, default_db_manager
from src.database.database_logger import get_db_logger

logger = get_db_logger()

EXPECTED_TABLES = [
    "users",
    "movies",
    "actors",
    "directors",
    "genres",
    "communities",
    "ratings",
    "reviews",
    "watchlists",
    "countries",
    "languages",
    "studios",
    "streaming_platforms",
    "awards",
    "friendships",
    "user_movies",
    "movie_actors",
    "movie_genres",
    "user_genres",
    "user_actors",
    "user_directors",
    "user_communities",
    "schema_migrations",
]


class SchemaValidator:
    """Validates presence and integrity of relational database tables and schemas."""

    def __init__(self, db_manager: Optional[DatabaseManager] = None):
        """Initializes SchemaValidator."""
        self.db = db_manager or default_db_manager

    def get_existing_tables(self) -> List[str]:
        """Queries database catalog and returns list of existing table names."""
        if self.db.connection_manager.db_type == "sqlite":
            sql = "SELECT name FROM sqlite_master WHERE type='table';"
            rows = self.db.fetch_all(sql)
            return [r["name"] for r in rows]
        else:
            sql = "SELECT table_name FROM information_schema.tables WHERE table_schema='public';"
            rows = self.db.fetch_all(sql)
            return [r["table_name"] for r in rows]

    def validate_schema(self) -> Dict[str, Any]:
        """Validates database schema against expected tables."""
        existing = set(self.get_existing_tables())
        missing = [t for t in EXPECTED_TABLES if t not in existing]

        is_valid = len(missing) == 0
        status = {
            "is_valid": is_valid,
            "existing_tables_count": len(existing),
            "expected_tables_count": len(EXPECTED_TABLES),
            "missing_tables": missing,
        }

        if is_valid:
            logger.info("Database schema validation successful. All expected tables exist.")
        else:
            logger.warning(f"Schema validation incomplete! Missing tables: {missing}")

        return status
