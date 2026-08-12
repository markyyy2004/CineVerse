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

MIGRATION_V2_DDL = """
-- Migration V2 DDL: Indexes & Moderation Tables
CREATE TABLE IF NOT EXISTS discussions (
    id TEXT PRIMARY KEY,
    community_id TEXT NOT NULL,
    author_id TEXT NOT NULL,
    title TEXT NOT NULL,
    content TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (community_id) REFERENCES communities(id),
    FOREIGN KEY (author_id) REFERENCES users(id)
);

CREATE INDEX IF NOT EXISTS idx_movies_popularity ON movies(vote_count, average_rating);
CREATE INDEX IF NOT EXISTS idx_ratings_user ON ratings(user_id);
CREATE INDEX IF NOT EXISTS idx_reviews_user ON reviews(user_id);
CREATE INDEX IF NOT EXISTS idx_reviews_timestamp ON reviews(timestamp);
CREATE INDEX IF NOT EXISTS idx_communities_category ON communities(category);
CREATE INDEX IF NOT EXISTS idx_discussions_community ON discussions(community_id);

CREATE TABLE IF NOT EXISTS user_blocks (
    blocker_id TEXT NOT NULL,
    blocked_id TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (blocker_id, blocked_id)
);

CREATE TABLE IF NOT EXISTS user_mutes (
    muter_id TEXT NOT NULL,
    muted_id TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (muter_id, muted_id)
);

CREATE TABLE IF NOT EXISTS content_reports (
    id TEXT PRIMARY KEY,
    reporter_id TEXT NOT NULL,
    entity_type TEXT NOT NULL,
    entity_id TEXT NOT NULL,
    reason TEXT NOT NULL,
    status TEXT DEFAULT 'pending',
    action_taken TEXT DEFAULT 'none',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX IF NOT EXISTS idx_reports_status ON content_reports(status);
"""

MIGRATION_V3_DDL = """
-- Migration V3 DDL: TMDB Metadata & Real YouTube Trailer support
CREATE INDEX IF NOT EXISTS idx_movies_title ON movies(title);
"""

MIGRATION_V4_DDL = """
-- Migration V4 DDL: Admin Role Management, Movie IMDb/Trailer metadata, Admin Activity Log
CREATE TABLE IF NOT EXISTS admin_activity_log (
    id TEXT PRIMARY KEY,
    admin_id TEXT NOT NULL,
    action TEXT NOT NULL,
    target_entity TEXT NOT NULL,
    target_id TEXT,
    details TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX IF NOT EXISTS idx_admin_log_created ON admin_activity_log(created_at);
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
            current_ver = 1

        if current_ver < 2:
            logger.info("Applying Migration V2: Production indexes and moderation schema...")
            self.db.execute_script(MIGRATION_V2_DDL)
            self.db.execute_query(
                "INSERT INTO schema_migrations (version, description) VALUES (?, ?);",
                (2, "Production indexes and moderation schema"),
            )
            logger.info("Migration V2 applied successfully.")
            current_ver = 2

        if current_ver < 3:
            logger.info("Applying Migration V3: TMDB real metadata and YouTube trailer support...")
            self.db.execute_script(MIGRATION_V3_DDL)
            # Add columns safely if not already present
            new_cols = [
                ("tmdb_id", "TEXT"),
                ("original_title", "TEXT"),
                ("poster_path", "TEXT"),
                ("backdrop_path", "TEXT"),
                ("popularity", "REAL DEFAULT 0.0"),
                ("original_language", "TEXT"),
                ("tagline", "TEXT"),
                ("youtube_video_id", "TEXT"),
            ]
            for col_name, col_type in new_cols:
                try:
                    self.db.execute_query(f"ALTER TABLE movies ADD COLUMN {col_name} {col_type};")
                except Exception:
                    pass  # Column already exists
            
            try:
                self.db.execute_query("CREATE INDEX IF NOT EXISTS idx_movies_tmdb_id ON movies(tmdb_id);")
            except Exception:
                pass

            self.db.execute_query(
                "INSERT INTO schema_migrations (version, description) VALUES (?, ?);",
                (3, "TMDB real metadata and YouTube trailer support"),
            )
            logger.info("Migration V3 applied successfully.")
            current_ver = 3

        if current_ver < 4:
            logger.info("Applying Migration V4: Admin role, movie metadata, and activity logging...")
            self.db.execute_script(MIGRATION_V4_DDL)
            self.db.execute_query(
                "INSERT INTO schema_migrations (version, description) VALUES (?, ?);",
                (4, "Admin role, movie metadata, and activity logging"),
            )
            logger.info("Migration V4 applied successfully.")
            current_ver = 4

        # Always ensure Migration V4 columns exist on tables
        user_cols = [
            ("role", "TEXT DEFAULT 'USER'"),
            ("is_active", "INTEGER DEFAULT 1"),
            ("updated_at", "TEXT"),
        ]
        for col_name, col_type in user_cols:
            try:
                self.db.execute_query(f"ALTER TABLE users ADD COLUMN {col_name} {col_type};")
            except Exception:
                pass

        movie_cols = [
            ("poster_url", "TEXT"),
            ("backdrop_url", "TEXT"),
            ("imdb_rating", "REAL DEFAULT 0.0"),
            ("imdb_vote_count", "INTEGER DEFAULT 0"),
            ("imdb_url", "TEXT"),
            ("youtube_trailer_url", "TEXT"),
            ("featured", "INTEGER DEFAULT 0"),
            ("trending", "INTEGER DEFAULT 0"),
            ("is_active", "INTEGER DEFAULT 1"),
            ("deleted_at", "TEXT"),
            ("updated_at", "TEXT"),
        ]
        for col_name, col_type in movie_cols:
            try:
                self.db.execute_query(f"ALTER TABLE movies ADD COLUMN {col_name} {col_type};")
            except Exception:
                pass


        logger.info(f"Database schema is up to date at version {current_ver}.")
        return current_ver



