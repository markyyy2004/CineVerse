"""Missing value handling module for CineVerse Data Cleaning Engine."""

from typing import Any, Dict, List, Tuple
from src.data_cleaning.cleaner_utils import logger


class MissingValueHandler:
    """Provides methods to impute missing fields or drop invalid records."""

    @staticmethod
    def handle_users(
        users: List[Dict[str, Any]]
    ) -> Tuple[List[Dict[str, Any]], int, int]:
        """Handles missing values and invalid fields in User records.

        Returns:
            Tuple of (cleaned_users, missing_values_fixed_count, records_dropped_count).
        """
        cleaned: List[Dict[str, Any]] = []
        fixed_count = 0
        dropped_count = 0

        for u in users:
            u_id = u.get("id")
            if u_id is None:
                dropped_count += 1
                continue

            # Username check
            if not u.get("username") or not str(u["username"]).strip():
                u["username"] = f"user_{u_id}"
                fixed_count += 1

            # Full name check
            if not u.get("full_name") or not str(u["full_name"]).strip():
                u["full_name"] = f"User {u_id}"
                fixed_count += 1

            # Bio check
            if not u.get("bio") or not str(u["bio"]).strip():
                u["bio"] = "Movie enthusiast and CineVerse member."
                fixed_count += 1

            # Age bounds check
            age = u.get("age")
            if age is None or not isinstance(age, (int, float)) or not (13 <= age <= 100):
                u["age"] = 25
                fixed_count += 1

            # Defaults for country & language
            if u.get("country_id") is None:
                u["country_id"] = 1
                fixed_count += 1
            if u.get("language_id") is None:
                u["language_id"] = 1
                fixed_count += 1

            # List fields default to empty lists
            for field in [
                "friends",
                "watched_movies",
                "watchlist",
                "favorite_genres",
                "favorite_actors",
                "favorite_directors",
                "joined_communities",
            ]:
                if u.get(field) is None:
                    u[field] = []
                    fixed_count += 1

            cleaned.append(u)

        logger.info(
            f"MissingValueHandler: Users processed. Imputed {fixed_count} values, dropped {dropped_count} records."
        )
        return cleaned, fixed_count, dropped_count

    @staticmethod
    def handle_movies(
        movies: List[Dict[str, Any]]
    ) -> Tuple[List[Dict[str, Any]], int, int]:
        """Handles missing values in Movie records."""
        cleaned: List[Dict[str, Any]] = []
        fixed_count = 0
        dropped_count = 0

        for m in movies:
            m_id = m.get("id")
            title = m.get("title")
            if m_id is None or not title or not str(title).strip():
                dropped_count += 1
                continue

            # Runtime check
            runtime = m.get("runtime", m.get("duration_minutes"))
            if runtime is None or not isinstance(runtime, (int, float)) or runtime <= 0:
                m["runtime"] = 100
                m["duration_minutes"] = 100
                fixed_count += 1

            # IMDb Rating check
            rating = m.get("imdb_rating", m.get("average_rating"))
            if rating is None or not isinstance(rating, (int, float)) or not (0.0 <= rating <= 10.0):
                m["imdb_rating"] = 5.0
                m["average_rating"] = 5.0
                fixed_count += 1

            # Director check
            if m.get("director_id") is None:
                m["director_id"] = 1
                fixed_count += 1

            # List defaults
            if not m.get("genre_ids"):
                m["genre_ids"] = [1]
                fixed_count += 1
            if m.get("actor_ids") is None:
                m["actor_ids"] = []
                fixed_count += 1

            cleaned.append(m)

        logger.info(
            f"MissingValueHandler: Movies processed. Imputed {fixed_count} values, dropped {dropped_count} records."
        )
        return cleaned, fixed_count, dropped_count

    @staticmethod
    def handle_persons(
        persons: List[Dict[str, Any]], person_type: str = "Person"
    ) -> Tuple[List[Dict[str, Any]], int, int]:
        """Handles missing values in Actor or Director records."""
        cleaned: List[Dict[str, Any]] = []
        fixed_count = 0
        dropped_count = 0

        for p in persons:
            p_id = p.get("id", p.get("actor_id", p.get("director_id")))
            name = p.get("name")
            if p_id is None or not name or not str(name).strip():
                dropped_count += 1
                continue

            if p.get("movie_ids") is None:
                p["movie_ids"] = []
                fixed_count += 1
            if p.get("award_ids") is None:
                p["award_ids"] = []
                fixed_count += 1

            cleaned.append(p)

        logger.info(
            f"MissingValueHandler: {person_type}s processed. Imputed {fixed_count} values, dropped {dropped_count} records."
        )
        return cleaned, fixed_count, dropped_count

    @staticmethod
    def handle_communities(
        communities: List[Dict[str, Any]]
    ) -> Tuple[List[Dict[str, Any]], int, int]:
        """Handles missing values in Community records."""
        cleaned: List[Dict[str, Any]] = []
        fixed_count = 0
        dropped_count = 0

        for c in communities:
            c_id = c.get("id")
            name = c.get("name")
            if c_id is None or not name or not str(name).strip():
                dropped_count += 1
                continue

            if c.get("description") is None or not str(c["description"]).strip():
                c["description"] = f"Community for {name} enthusiasts."
                fixed_count += 1

            if c.get("member_count") is None or c["member_count"] < 0:
                c["member_count"] = 0
                fixed_count += 1

            cleaned.append(c)

        logger.info(
            f"MissingValueHandler: Communities processed. Imputed {fixed_count} values, dropped {dropped_count} records."
        )
        return cleaned, fixed_count, dropped_count

    @staticmethod
    def handle_reviews(
        reviews: List[Dict[str, Any]]
    ) -> Tuple[List[Dict[str, Any]], int, int]:
        """Handles missing values in Review records."""
        cleaned: List[Dict[str, Any]] = []
        fixed_count = 0
        dropped_count = 0

        for r in reviews:
            r_id = r.get("id")
            text = r.get("review", r.get("review_text"))
            u_id = r.get("user_id")
            m_id = r.get("movie_id")

            if r_id is None or u_id is None or m_id is None or not text or not str(text).strip():
                dropped_count += 1
                continue

            likes_val = r.get("likes")
            if likes_val is None or (isinstance(likes_val, (int, float)) and likes_val < 0):
                r["likes"] = 0
                fixed_count += 1

            cleaned.append(r)

        logger.info(
            f"MissingValueHandler: Reviews processed. Imputed {fixed_count} values, dropped {dropped_count} records."
        )
        return cleaned, fixed_count, dropped_count
