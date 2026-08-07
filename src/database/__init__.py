"""Database package for CineVerse persistence layer."""

from src.database.connection import DatabaseConnection, default_connection_manager
from src.database.database_manager import DatabaseManager, default_db_manager
from src.database.migrations import MigrationManager
from src.database.seed_database import DatabaseSeeder
from src.database.transaction_manager import TransactionManager, default_transaction_manager
from src.database.query_builder import QueryBuilder
from src.database.base_repository import BaseRepository
from src.database.repository import (
    UserRepository,
    MovieRepository,
    ActorRepository,
    DirectorRepository,
    GenreRepository,
    CommunityRepository,
    RatingRepository,
    ReviewRepository,
    WatchlistRepository,
    FriendshipRepository,
)
from src.database.database_cache import DatabaseCache, default_db_cache
from src.database.database_logger import get_db_logger
from src.database.schema_validator import SchemaValidator
from src.database.backup_manager import BackupManager
from src.database.restore_manager import RestoreManager

__all__ = [
    "DatabaseConnection",
    "default_connection_manager",
    "DatabaseManager",
    "default_db_manager",
    "MigrationManager",
    "DatabaseSeeder",
    "TransactionManager",
    "default_transaction_manager",
    "QueryBuilder",
    "BaseRepository",
    "UserRepository",
    "MovieRepository",
    "ActorRepository",
    "DirectorRepository",
    "GenreRepository",
    "CommunityRepository",
    "RatingRepository",
    "ReviewRepository",
    "WatchlistRepository",
    "FriendshipRepository",
    "DatabaseCache",
    "default_db_cache",
    "get_db_logger",
    "SchemaValidator",
    "BackupManager",
    "RestoreManager",
]
