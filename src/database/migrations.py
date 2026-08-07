"""Database migrations engine managing version tracking, schema creation, and DDL updates."""

from typing import Dict, List, Any, Optional
from src.database.database_manager import DatabaseManager, default_db_manager
from src.database.database_logger import get_db_logger

logger = get_db_logger()


MIGRATION_V1_DDL = """
-- Schema Migrations Tracking Table
CREATE TABLE IF NOT EXISTS schema_migrations (
    version INTEGER PRIMARY KEY,
    description TEXT NOT NULL,
    applied_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Lookups & Entity Tables
CREATE TABLE IF NOT EXISTS countries (
    id TEXT PRIMARY KEY,
    name TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS languages (
    id TEXT PRIMARY KEY,
    name TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS studios (
    id TEXT PRIMARY KEY,
    name TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS streaming_platforms (
    id TEXT PRIMARY KEY,
    name TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS awards (
    id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    category TEXT
);

CREATE TABLE IF NOT EXISTS genres (
    id TEXT PRIMARY KEY,
    name TEXT UNIQUE NOT NULL
);

CREATE TABLE IF NOT EXISTS users (
    id TEXT PRIMARY KEY,
    username TEXT UNIQUE NOT NULL,
    full_name TEXT NOT NULL,
    password TEXT,
    age INTEGER,
    bio TEXT,
    country_id TEXT,
    language_id TEXT,
    email TEXT,
    join_date TEXT,
    activity_level TEXT DEFAULT 'New User',
    social_score INTEGER DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (country_id) REFERENCES countries(id),
    FOREIGN KEY (language_id) REFERENCES languages(id)
);

CREATE TABLE IF NOT EXISTS directors (
    id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    country_id TEXT,
    birth_year INTEGER,
    FOREIGN KEY (country_id) REFERENCES countries(id)
);

CREATE TABLE IF NOT EXISTS actors (
    id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    country_id TEXT,
    birth_year INTEGER,
    nationality TEXT,
    FOREIGN KEY (country_id) REFERENCES countries(id)
);

CREATE TABLE IF NOT EXISTS movies (
    id TEXT PRIMARY KEY,
    title TEXT NOT NULL,
    release_year INTEGER,
    duration_minutes INTEGER,
    synopsis TEXT,
    director_id TEXT,
    studio_id TEXT,
    country_id TEXT,
    language_id TEXT,
    average_rating REAL DEFAULT 0.0,
    vote_count INTEGER DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (director_id) REFERENCES directors(id),
    FOREIGN KEY (studio_id) REFERENCES studios(id),
    FOREIGN KEY (country_id) REFERENCES countries(id),
    FOREIGN KEY (language_id) REFERENCES languages(id)
);

CREATE TABLE IF NOT EXISTS communities (
    id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    description TEXT,
    creator_id TEXT,
    topic_genre_id TEXT,
    member_count INTEGER DEFAULT 1,
    category TEXT DEFAULT 'General',
    created_date TEXT,
    FOREIGN KEY (creator_id) REFERENCES users(id),
    FOREIGN KEY (topic_genre_id) REFERENCES genres(id)
);

CREATE TABLE IF NOT EXISTS ratings (
    id TEXT PRIMARY KEY,
    user_id TEXT NOT NULL,
    movie_id TEXT NOT NULL,
    score REAL NOT NULL,
    timestamp TEXT,
    FOREIGN KEY (user_id) REFERENCES users(id),
    FOREIGN KEY (movie_id) REFERENCES movies(id)
);

CREATE TABLE IF NOT EXISTS reviews (
    id TEXT PRIMARY KEY,
    user_id TEXT NOT NULL,
    movie_id TEXT NOT NULL,
    review_text TEXT NOT NULL,
    likes_count INTEGER DEFAULT 0,
    timestamp TEXT,
    FOREIGN KEY (user_id) REFERENCES users(id),
    FOREIGN KEY (movie_id) REFERENCES movies(id)
);

CREATE TABLE IF NOT EXISTS watchlists (
    id TEXT PRIMARY KEY,
    user_id TEXT NOT NULL,
    movie_id TEXT NOT NULL,
    added_date TEXT,
    FOREIGN KEY (user_id) REFERENCES users(id),
    FOREIGN KEY (movie_id) REFERENCES movies(id)
);

CREATE TABLE IF NOT EXISTS friendships (
    user_id TEXT NOT NULL,
    friend_id TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (user_id, friend_id),
    FOREIGN KEY (user_id) REFERENCES users(id),
    FOREIGN KEY (friend_id) REFERENCES users(id)
);

-- Junction Tables
CREATE TABLE IF NOT EXISTS user_movies (
    user_id TEXT NOT NULL,
    movie_id TEXT NOT NULL,
    PRIMARY KEY (user_id, movie_id),
    FOREIGN KEY (user_id) REFERENCES users(id),
    FOREIGN KEY (movie_id) REFERENCES movies(id)
);

CREATE TABLE IF NOT EXISTS movie_actors (
    movie_id TEXT NOT NULL,
    actor_id TEXT NOT NULL,
    PRIMARY KEY (movie_id, actor_id),
    FOREIGN KEY (movie_id) REFERENCES movies(id),
    FOREIGN KEY (actor_id) REFERENCES actors(id)
);

CREATE TABLE IF NOT EXISTS movie_genres (
    movie_id TEXT NOT NULL,
    genre_id TEXT NOT NULL,
    PRIMARY KEY (movie_id, genre_id),
    FOREIGN KEY (movie_id) REFERENCES movies(id),
    FOREIGN KEY (genre_id) REFERENCES genres(id)
);

CREATE TABLE IF NOT EXISTS user_genres (
    user_id TEXT NOT NULL,
    genre_id TEXT NOT NULL,
    PRIMARY KEY (user_id, genre_id),
    FOREIGN KEY (user_id) REFERENCES users(id),
    FOREIGN KEY (genre_id) REFERENCES genres(id)
);

CREATE TABLE IF NOT EXISTS user_actors (
    user_id TEXT NOT NULL,
    actor_id TEXT NOT NULL,
    PRIMARY KEY (user_id, actor_id),
    FOREIGN KEY (user_id) REFERENCES users(id),
    FOREIGN KEY (actor_id) REFERENCES actors(id)
);

CREATE TABLE IF NOT EXISTS user_directors (
    user_id TEXT NOT NULL,
    director_id TEXT NOT NULL,
    PRIMARY KEY (user_id, director_id),
    FOREIGN KEY (user_id) REFERENCES users(id),
    FOREIGN KEY (director_id) REFERENCES directors(id)
);

CREATE TABLE IF NOT EXISTS user_communities (
    user_id TEXT NOT NULL,
    community_id TEXT NOT NULL,
    role TEXT DEFAULT 'member',
    PRIMARY KEY (user_id, community_id),
    FOREIGN KEY (user_id) REFERENCES users(id),
    FOREIGN KEY (community_id) REFERENCES communities(id)
);

-- High-performance indexes for fast queries
CREATE INDEX IF NOT EXISTS idx_movies_rating ON movies(average_rating);
CREATE INDEX IF NOT EXISTS idx_movies_year ON movies(release_year);
CREATE INDEX IF NOT EXISTS idx_ratings_user_movie ON ratings(user_id, movie_id);
CREATE INDEX IF NOT EXISTS idx_reviews_movie ON reviews(movie_id);
CREATE INDEX IF NOT EXISTS idx_users_username ON users(username);
"""


class MigrationManager:
    """Manages applying, rolling back, and tracking database schema migrations."""

    def __init__(self, db_manager: Optional[DatabaseManager] = None):
        """Initializes MigrationManager."""
        self.db = db_manager or default_db_manager

    def get_current_version(self) -> int:
        """Returns the latest applied migration version number."""
        try:
            row = self.db.fetch_one("SELECT MAX(version) AS current_ver FROM schema_migrations;")
            if row and row.get("current_ver") is not None:
                return int(row["current_ver"])
            return 0
        except Exception:
            return 0

    def run_migrations(self) -> int:
        """Applies pending database migrations sequentially."""
        current_ver = self.get_current_version()
        if current_ver < 1:
            logger.info("Applying Migration V1: Initial relational database schema creation...")
            self.db.execute_script(MIGRATION_V1_DDL)
            self.db.execute_query(
                "INSERT INTO schema_migrations (version, description) VALUES (?, ?);",
                (1, "Initial relational schema creation"),
            )
            logger.info("Migration V1 applied successfully.")
            return 1
        
        logger.info(f"Database schema is up to date at version {current_ver}.")
        return current_ver
