"""Concrete entity repository implementations for Users, Movies, Actors, Directors, Genres, Communities, Ratings, and Reviews."""

from typing import Any, Dict, List, Optional
from src.database.base_repository import BaseRepository
from src.database.database_manager import DatabaseManager, default_db_manager


class UserRepository(BaseRepository[Dict[str, Any]]):
    """Repository for User entity operations."""

    def __init__(self, db_manager: Optional[DatabaseManager] = None):
        super().__init__(table_name="users", id_column="id", db_manager=db_manager)

    def get_by_username(self, username: str) -> Optional[Dict[str, Any]]:
        """Retrieves user record by unique handle username."""
        res = self.find_by({"username": username}, limit=1)
        return res[0] if res else None


class MovieRepository(BaseRepository[Dict[str, Any]]):
    """Repository for Movie entity operations."""

    def __init__(self, db_manager: Optional[DatabaseManager] = None):
        super().__init__(table_name="movies", id_column="id", db_manager=db_manager)

    def get_top_rated(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Retrieves top rated movies ordered by average rating and vote count."""
        sql = f"SELECT * FROM {self.table_name} ORDER BY average_rating DESC, vote_count DESC LIMIT {int(limit)};"
        return self.db.fetch_all(sql)

    def get_by_director(self, director_id: str) -> List[Dict[str, Any]]:
        """Retrieves movies directed by specified director ID."""
        return self.find_by({"director_id": director_id})

    def get_by_tmdb_id(self, tmdb_id: str) -> Optional[Dict[str, Any]]:
        """Retrieves movie record by TMDB ID."""
        res = self.find_by({"tmdb_id": str(tmdb_id)}, limit=1)
        return res[0] if res else None



class ActorRepository(BaseRepository[Dict[str, Any]]):
    """Repository for Actor entity operations."""

    def __init__(self, db_manager: Optional[DatabaseManager] = None):
        super().__init__(table_name="actors", id_column="id", db_manager=db_manager)

    def get_by_name(self, name: str) -> Optional[Dict[str, Any]]:
        """Retrieves actor by full name."""
        res = self.find_by({"name": name}, limit=1)
        return res[0] if res else None


class DirectorRepository(BaseRepository[Dict[str, Any]]):
    """Repository for Director entity operations."""

    def __init__(self, db_manager: Optional[DatabaseManager] = None):
        super().__init__(table_name="directors", id_column="id", db_manager=db_manager)


class GenreRepository(BaseRepository[Dict[str, Any]]):
    """Repository for Genre entity operations."""

    def __init__(self, db_manager: Optional[DatabaseManager] = None):
        super().__init__(table_name="genres", id_column="id", db_manager=db_manager)

    def get_by_name(self, name: str) -> Optional[Dict[str, Any]]:
        """Retrieves genre by name."""
        res = self.find_by({"name": name}, limit=1)
        return res[0] if res else None


class CommunityRepository(BaseRepository[Dict[str, Any]]):
    """Repository for Community group operations."""

    def __init__(self, db_manager: Optional[DatabaseManager] = None):
        super().__init__(table_name="communities", id_column="id", db_manager=db_manager)

    def get_largest_communities(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Retrieves communities ordered by member count."""
        sql = f"SELECT * FROM {self.table_name} ORDER BY member_count DESC LIMIT {int(limit)};"
        return self.db.fetch_all(sql)


class RatingRepository(BaseRepository[Dict[str, Any]]):
    """Repository for user Rating logs."""

    def __init__(self, db_manager: Optional[DatabaseManager] = None):
        super().__init__(table_name="ratings", id_column="id", db_manager=db_manager)

    def get_user_rating_for_movie(self, user_id: str, movie_id: str) -> Optional[Dict[str, Any]]:
        """Retrieves rating entry for given user and movie."""
        res = self.find_by({"user_id": user_id, "movie_id": movie_id}, limit=1)
        return res[0] if res else None


class ReviewRepository(BaseRepository[Dict[str, Any]]):
    """Repository for user Review text posts."""

    def __init__(self, db_manager: Optional[DatabaseManager] = None):
        super().__init__(table_name="reviews", id_column="id", db_manager=db_manager)

    def get_reviews_for_movie(self, movie_id: str, limit: int = 20) -> List[Dict[str, Any]]:
        """Retrieves reviews written for specified movie."""
        return self.find_by({"movie_id": movie_id}, limit=limit)


class WatchlistRepository(BaseRepository[Dict[str, Any]]):
    """Repository for Watchlist entries."""

    def __init__(self, db_manager: Optional[DatabaseManager] = None):
        super().__init__(table_name="watchlists", id_column="id", db_manager=db_manager)


class FriendshipRepository(BaseRepository[Dict[str, Any]]):
    """Repository for user Friendship social graph connections."""

    def __init__(self, db_manager: Optional[DatabaseManager] = None):
        super().__init__(table_name="friendships", id_column="user_id", db_manager=db_manager)

    def get_user_friends(self, user_id: str) -> List[str]:
        """Retrieves list of friend user IDs for specified user."""
        rows = self.find_by({"user_id": str(user_id)})
        return [r["friend_id"] for r in rows]
