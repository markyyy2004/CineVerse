"""CineVerse Data Loader Module.

Provides reusable Data Access Layer (DAL) functionality, in-memory caching,
schema validation, custom exception handling, and file persistence routines.
"""

from src.data_loader.cache import CacheManager
from src.data_loader.exceptions import (
    CorruptedFileError,
    DataLoaderError,
    DatasetNotFoundError,
    DuplicateIDError,
    InvalidReferenceError,
    ValidationError,
)
from src.data_loader.file_loader import FileLoader
from src.data_loader.loader import DataLoader
from src.data_loader.validators import DatasetValidator

# Default global singleton instance
data_loader = DataLoader()

# Convenience wrapper functions binding to default data_loader instance
load_users = data_loader.load_users
load_movies = data_loader.load_movies
load_actors = data_loader.load_actors
load_directors = data_loader.load_directors
load_genres = data_loader.load_genres
load_communities = data_loader.load_communities
load_ratings = data_loader.load_ratings
load_reviews = data_loader.load_reviews
load_friendships = data_loader.load_friendships
load_watchlists = data_loader.load_watchlists
load_all = data_loader.load_all
clear_cache = data_loader.clear_cache
reload_data = data_loader.reload_data
load_json = FileLoader.load_json
save_json = FileLoader.save_json

__all__ = [
    "DataLoader",
    "FileLoader",
    "CacheManager",
    "DatasetValidator",
    "DataLoaderError",
    "DatasetNotFoundError",
    "ValidationError",
    "DuplicateIDError",
    "InvalidReferenceError",
    "CorruptedFileError",
    "data_loader",
    "load_users",
    "load_movies",
    "load_actors",
    "load_directors",
    "load_genres",
    "load_communities",
    "load_ratings",
    "load_reviews",
    "load_friendships",
    "load_watchlists",
    "load_all",
    "clear_cache",
    "reload_data",
    "load_json",
    "save_json",
]
