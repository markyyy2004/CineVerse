"""Database seeding module importing cleaned JSON dataset into relational database tables."""

import json
import time
from pathlib import Path
from typing import Dict, List, Any, Optional, Set

from src.database.database_manager import DatabaseManager, default_db_manager
from src.database.migrations import MigrationManager
from src.database.database_logger import get_db_logger
from src.database.database_utils import get_placeholder

logger = get_db_logger()


class DatabaseSeeder:
    """Imports JSON dataset entities from data/cleaned/ into SQLite / PostgreSQL tables."""

    def __init__(self, data_dir: Optional[Path] = None, db_manager: Optional[DatabaseManager] = None):
        """Initializes DatabaseSeeder.
        
        Args:
            data_dir: Path to directory containing JSON datasets. Defaults to data/cleaned.
            db_manager: DatabaseManager instance.
        """
        self.data_dir = data_dir or Path("data/cleaned")
        if not self.data_dir.exists():
            self.data_dir = Path("data/generated")
        self.db = db_manager or default_db_manager
        self.migration_manager = MigrationManager(self.db)
        self.ph = get_placeholder(self.db.connection_manager.db_type)

    def _load_json(self, filename: str) -> List[Dict[str, Any]]:
        """Loads JSON file content if present."""
        path = self.data_dir / filename
        if not path.exists():
            logger.warning(f"Seed file missing: {path}")
            return []
        try:
            with open(path, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception as e:
            logger.error(f"Error loading {path}: {e}")
            return []

    def _opt_str(self, val: Any) -> Optional[str]:
        """Returns string representation if non-empty, else None (SQL NULL)."""
        if val is None:
            return None
        s = str(val).strip()
        return s if s else None

    def _get_existing_ids(self, table_name: str) -> Set[str]:
        """Queries database and returns set of existing primary key IDs for entity table."""
        rows = self.db.fetch_all(f"SELECT id FROM {table_name};")
        return set(str(r["id"]) for r in rows)

    def seed_all(self, max_items: Optional[int] = None) -> Dict[str, int]:
        """Runs migrations and seeds all datasets into database tables."""
        start_time = time.time()
        logger.info("Starting database seeding process...")
        self.migration_manager.run_migrations()

        counts = {}

        # 1. Lookups: countries, languages, genres, studios, streaming_platforms, awards
        counts["countries"] = self.seed_lookups("countries.json", "countries", "country_id", "country_name")
        counts["languages"] = self.seed_lookups("languages.json", "languages", "language_id", "language_name")
        counts["genres"] = self.seed_genres()
        counts["studios"] = self.seed_lookups("studios.json", "studios", "studio_id", "name")
        counts["streaming_platforms"] = self.seed_lookups("streaming_platforms.json", "streaming_platforms", "platform_id", "name")
        counts["awards"] = self.seed_lookups("awards.json", "awards", "award_id", "name")

        # 2. Directors & Actors
        counts["directors"] = self.seed_directors(max_items)
        counts["actors"] = self.seed_actors(max_items)

        # 3. Users & Movies
        counts["users"] = self.seed_users(max_items)
        counts["movies"] = self.seed_movies(max_items)

        # 4. Communities, Ratings, Reviews, Watchlists, Friendships
        counts["communities"] = self.seed_communities(max_items)
        counts["ratings"] = self.seed_ratings(max_items)
        counts["reviews"] = self.seed_reviews(max_items)
        counts["watchlists"] = self.seed_watchlists(max_items)
        counts["friendships"] = self.seed_friendships(max_items)

        elapsed = time.time() - start_time
        logger.info(f"Database seeding completed in {elapsed:.2f} seconds. Summary: {counts}")
        return counts

    def seed_lookups(self, filename: str, table_name: str, id_col: str, name_col: str) -> int:
        """Seeds simple lookup table (id, name)."""
        data = self._load_json(filename)
        if not data:
            return 0
        batch = []
        for item in data:
            idx = str(item.get(id_col, item.get("id", "")))
            name = str(item.get(name_col, item.get("name", "")))
            if idx and name:
                batch.append((idx, name))
        if batch:
            sql = f"INSERT OR IGNORE INTO {table_name} (id, name) VALUES ({self.ph}, {self.ph});"
            return self.db.execute_batch(sql, batch)
        return 0

    def seed_genres(self) -> int:
        """Seeds genres table."""
        data = self._load_json("genres.json")
        if not data:
            return 0
        batch = []
        for item in data:
            g_id = str(item.get("genre_id", item.get("id", "")))
            name = str(item.get("genre_name", item.get("name", "")))
            if g_id and name:
                batch.append((g_id, name))
        if batch:
            sql = f"INSERT OR IGNORE INTO genres (id, name) VALUES ({self.ph}, {self.ph});"
            return self.db.execute_batch(sql, batch)
        return 0

    def seed_directors(self, max_items: Optional[int] = None) -> int:
        """Seeds directors table."""
        data = self._load_json("directors.json")
        if max_items:
            data = data[:max_items]
        countries = self._get_existing_ids("countries")
        batch = []
        for d in data:
            d_id = str(d.get("director_id", d.get("id", "")))
            name = str(d.get("name", ""))
            c_id = self._opt_str(d.get("nationality", d.get("country_id")))
            if c_id and c_id not in countries:
                c_id = None
            byear = int(d.get("birth_year", 1970)) if d.get("birth_year") else 1970
            if d_id and name:
                batch.append((d_id, name, c_id, byear))
        if batch:
            sql = f"INSERT OR IGNORE INTO directors (id, name, country_id, birth_year) VALUES ({self.ph}, {self.ph}, {self.ph}, {self.ph});"
            return self.db.execute_batch(sql, batch)
        return 0

    def seed_actors(self, max_items: Optional[int] = None) -> int:
        """Seeds actors table."""
        data = self._load_json("actors.json")
        if max_items:
            data = data[:max_items]
        countries = self._get_existing_ids("countries")
        batch = []
        for a in data:
            a_id = str(a.get("actor_id", a.get("id", "")))
            name = str(a.get("name", ""))
            c_id = self._opt_str(a.get("country_id"))
            if c_id and c_id not in countries:
                c_id = None
            nat = str(a.get("nationality", ""))
            byear = int(a.get("birth_year", 1980)) if a.get("birth_year") else 1980
            if a_id and name:
                batch.append((a_id, name, c_id, byear, nat))
        if batch:
            sql = f"INSERT OR IGNORE INTO actors (id, name, country_id, birth_year, nationality) VALUES ({self.ph}, {self.ph}, {self.ph}, {self.ph}, {self.ph});"
            return self.db.execute_batch(sql, batch)
        return 0

    def seed_users(self, max_items: Optional[int] = None) -> int:
        """Seeds users table and user relational preferences."""
        data = self._load_json("users.json")
        if max_items:
            data = data[:max_items]
        countries = self._get_existing_ids("countries")
        languages = self._get_existing_ids("languages")

        batch = []
        user_movies_batch = []
        user_genres_batch = []
        user_communities_batch = []

        for u in data:
            u_id = str(u.get("id", u.get("user_id", "")))
            uname = str(u.get("username", f"user_{u_id}"))
            fname = str(u.get("full_name", f"User {u_id}"))
            age = int(u.get("age", 25))
            bio = str(u.get("bio", ""))
            country = self._opt_str(u.get("country"))
            if country and country not in countries:
                country = None
            lang = self._opt_str(u.get("language"))
            if lang and lang not in languages:
                lang = None

            email = str(u.get("email", f"{uname}@example.com"))
            join_date = str(u.get("join_date", "2026-01-01"))
            act = str(u.get("activity_level", "New User"))
            score = int(u.get("social_score", 0))

            if u_id:
                batch.append((u_id, uname, fname, age, bio, country, lang, email, join_date, act, score))
                
                for m_id in u.get("watched_movies", []):
                    user_movies_batch.append((u_id, str(m_id)))
                for g_id in u.get("favorite_genres", []):
                    user_genres_batch.append((u_id, str(g_id)))
                for c_id in u.get("joined_communities", []):
                    user_communities_batch.append((u_id, str(c_id)))

        if batch:
            sql = f"""INSERT OR IGNORE INTO users 
                      (id, username, full_name, age, bio, country_id, language_id, email, join_date, activity_level, social_score) 
                      VALUES ({self.ph}, {self.ph}, {self.ph}, {self.ph}, {self.ph}, {self.ph}, {self.ph}, {self.ph}, {self.ph}, {self.ph}, {self.ph});"""
            inserted = self.db.execute_batch(sql, batch)

            # Filter valid FKs before inserting into junction tables
            valid_movies = self._get_existing_ids("movies")
            valid_genres = self._get_existing_ids("genres")
            valid_communities = self._get_existing_ids("communities")

            valid_um = [um for um in user_movies_batch if um[1] in valid_movies]
            valid_ug = [ug for ug in user_genres_batch if ug[1] in valid_genres]
            valid_uc = [uc for uc in user_communities_batch if uc[1] in valid_communities]

            if valid_um:
                self.db.execute_batch(f"INSERT OR IGNORE INTO user_movies (user_id, movie_id) VALUES ({self.ph}, {self.ph});", valid_um)
            if valid_ug:
                self.db.execute_batch(f"INSERT OR IGNORE INTO user_genres (user_id, genre_id) VALUES ({self.ph}, {self.ph});", valid_ug)
            if valid_uc:
                self.db.execute_batch(f"INSERT OR IGNORE INTO user_communities (user_id, community_id) VALUES ({self.ph}, {self.ph});", valid_uc)

            return inserted
        return 0

    def seed_movies(self, max_items: Optional[int] = None) -> int:
        """Seeds movies table and movie_actors / movie_genres relation tables."""
        data = self._load_json("movies.json")
        if max_items:
            data = data[:max_items]

        directors = self._get_existing_ids("directors")
        studios = self._get_existing_ids("studios")
        countries = self._get_existing_ids("countries")
        languages = self._get_existing_ids("languages")

        batch = []
        movie_actors_batch = []
        movie_genres_batch = []

        for m in data:
            m_id = str(m.get("movie_id", m.get("id", "")))
            title = str(m.get("title", ""))
            year = int(m.get("release_year", 2020))
            duration = int(m.get("duration_minutes", 120))
            synopsis = str(m.get("synopsis", ""))
            d_id = self._opt_str(m.get("director_id"))
            if d_id and d_id not in directors:
                d_id = None
            st_id = self._opt_str(m.get("studio_id"))
            if st_id and st_id not in studios:
                st_id = None
            c_id = self._opt_str(m.get("country_id"))
            if c_id and c_id not in countries:
                c_id = None
            l_id = self._opt_str(m.get("language_id"))
            if l_id and l_id not in languages:
                l_id = None

            avg_r = float(m.get("average_rating", 0.0))
            votes = int(m.get("vote_count", 0))

            if m_id and title:
                batch.append((m_id, title, year, duration, synopsis, d_id, st_id, c_id, l_id, avg_r, votes))
                
                for a_id in m.get("actor_ids", []):
                    movie_actors_batch.append((m_id, str(a_id)))
                for g_id in m.get("genre_ids", []):
                    movie_genres_batch.append((m_id, str(g_id)))

        if batch:
            sql = f"""INSERT OR IGNORE INTO movies 
                      (id, title, release_year, duration_minutes, synopsis, director_id, studio_id, country_id, language_id, average_rating, vote_count) 
                      VALUES ({self.ph}, {self.ph}, {self.ph}, {self.ph}, {self.ph}, {self.ph}, {self.ph}, {self.ph}, {self.ph}, {self.ph}, {self.ph});"""
            inserted = self.db.execute_batch(sql, batch)

            valid_actors = self._get_existing_ids("actors")
            valid_genres = self._get_existing_ids("genres")

            valid_ma = [ma for ma in movie_actors_batch if ma[1] in valid_actors]
            valid_mg = [mg for mg in movie_genres_batch if mg[1] in valid_genres]

            if valid_ma:
                self.db.execute_batch(f"INSERT OR IGNORE INTO movie_actors (movie_id, actor_id) VALUES ({self.ph}, {self.ph});", valid_ma)
            if valid_mg:
                self.db.execute_batch(f"INSERT OR IGNORE INTO movie_genres (movie_id, genre_id) VALUES ({self.ph}, {self.ph});", valid_mg)

            return inserted
        return 0

    def seed_communities(self, max_items: Optional[int] = None) -> int:
        """Seeds communities table."""
        data = self._load_json("communities.json")
        if max_items:
            data = data[:max_items]

        users = self._get_existing_ids("users")
        genres = self._get_existing_ids("genres")

        batch = []
        for c in data:
            c_id = str(c.get("community_id", c.get("id", "")))
            name = str(c.get("name", ""))
            desc = str(c.get("description", ""))
            creator = self._opt_str(c.get("creator_id"))
            if creator and creator not in users:
                creator = None
            topic_g = self._opt_str(c.get("topic_genre_id"))
            if topic_g and topic_g not in genres:
                topic_g = None

            m_count = int(c.get("member_count", 1))
            cat = str(c.get("category", "General"))
            c_date = str(c.get("created_date", ""))
            if c_id and name:
                batch.append((c_id, name, desc, creator, topic_g, m_count, cat, c_date))

        if batch:
            sql = f"""INSERT OR IGNORE INTO communities 
                      (id, name, description, creator_id, topic_genre_id, member_count, category, created_date) 
                      VALUES ({self.ph}, {self.ph}, {self.ph}, {self.ph}, {self.ph}, {self.ph}, {self.ph}, {self.ph});"""
            return self.db.execute_batch(sql, batch)
        return 0

    def seed_ratings(self, max_items: Optional[int] = None) -> int:
        """Seeds ratings table."""
        data = self._load_json("ratings.json")
        if max_items:
            data = data[:max_items]
        users = self._get_existing_ids("users")
        movies = self._get_existing_ids("movies")

        batch = []
        for r in data:
            r_id = str(r.get("rating_id", r.get("id", "")))
            u_id = str(r.get("user_id", ""))
            m_id = str(r.get("movie_id", ""))
            score = float(r.get("score", 4.0))
            ts = str(r.get("timestamp", ""))
            if r_id and u_id in users and m_id in movies:
                batch.append((r_id, u_id, m_id, score, ts))
        if batch:
            sql = f"INSERT OR IGNORE INTO ratings (id, user_id, movie_id, score, timestamp) VALUES ({self.ph}, {self.ph}, {self.ph}, {self.ph}, {self.ph});"
            return self.db.execute_batch(sql, batch)
        return 0

    def seed_reviews(self, max_items: Optional[int] = None) -> int:
        """Seeds reviews table."""
        data = self._load_json("reviews.json")
        if max_items:
            data = data[:max_items]
        users = self._get_existing_ids("users")
        movies = self._get_existing_ids("movies")

        batch = []
        for rev in data:
            rev_id = str(rev.get("review_id", rev.get("id", "")))
            u_id = str(rev.get("user_id", ""))
            m_id = str(rev.get("movie_id", ""))
            text = str(rev.get("review_text", ""))
            likes = int(rev.get("likes_count", 0))
            ts = str(rev.get("timestamp", ""))
            if rev_id and u_id in users and m_id in movies:
                batch.append((rev_id, u_id, m_id, text, likes, ts))
        if batch:
            sql = f"INSERT OR IGNORE INTO reviews (id, user_id, movie_id, review_text, likes_count, timestamp) VALUES ({self.ph}, {self.ph}, {self.ph}, {self.ph}, {self.ph}, {self.ph});"
            return self.db.execute_batch(sql, batch)
        return 0

    def seed_watchlists(self, max_items: Optional[int] = None) -> int:
        """Seeds watchlists table."""
        data = self._load_json("watchlists.json")
        if max_items:
            data = data[:max_items]
        users = self._get_existing_ids("users")
        movies = self._get_existing_ids("movies")

        batch = []
        for w in data:
            w_id = str(w.get("watchlist_id", w.get("id", "")))
            u_id = str(w.get("user_id", ""))
            m_id = str(w.get("movie_id", ""))
            dt = str(w.get("added_date", ""))
            if w_id and u_id in users and m_id in movies:
                batch.append((w_id, u_id, m_id, dt))
        if batch:
            sql = f"INSERT OR IGNORE INTO watchlists (id, user_id, movie_id, added_date) VALUES ({self.ph}, {self.ph}, {self.ph}, {self.ph});"
            return self.db.execute_batch(sql, batch)
        return 0

    def seed_friendships(self, max_items: Optional[int] = None) -> int:
        """Seeds friendships table."""
        data = self._load_json("friendships.json")
        if max_items:
            data = data[:max_items]
        users = self._get_existing_ids("users")

        batch = []
        for f in data:
            u_id = str(f.get("user_id", f.get("user1_id", "")))
            fr_id = str(f.get("friend_id", f.get("user2_id", "")))
            if u_id in users and fr_id in users and u_id != fr_id:
                batch.append((u_id, fr_id))
        if batch:
            sql = f"INSERT OR IGNORE INTO friendships (user_id, friend_id) VALUES ({self.ph}, {self.ph});"
            return self.db.execute_batch(sql, batch)
        return 0
