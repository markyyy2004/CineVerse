"""Universal search service for searching across entities."""

from typing import Dict, List, Any
from src.database.repository import UserRepository, MovieRepository, ActorRepository, DirectorRepository, CommunityRepository


class SearchService:
    """Service handling multi-entity universal search queries."""

    def __init__(self):
        self.user_repo = UserRepository()
        self.movie_repo = MovieRepository()
        self.actor_repo = ActorRepository()
        self.director_repo = DirectorRepository()
        self.comm_repo = CommunityRepository()

    def universal_search(self, query: str, limit: int = 10) -> Dict[str, Any]:
        """Searches across movies, users, actors, directors, and communities."""
        q = f"%{query}%"
        movies = self.movie_repo.db.fetch_all("SELECT * FROM movies WHERE title LIKE ? LIMIT ?;", (q, limit))
        users = self.user_repo.db.fetch_all("SELECT * FROM users WHERE username LIKE ? OR full_name LIKE ? LIMIT ?;", (q, q, limit))
        actors = self.actor_repo.db.fetch_all("SELECT * FROM actors WHERE name LIKE ? LIMIT ?;", (q, limit))
        directors = self.director_repo.db.fetch_all("SELECT * FROM directors WHERE name LIKE ? LIMIT ?;", (q, limit))
        communities = self.comm_repo.db.fetch_all("SELECT * FROM communities WHERE name LIKE ? OR description LIKE ? LIMIT ?;", (q, q, limit))

        return {
            "query": query,
            "movies": movies,
            "users": users,
            "actors": actors,
            "directors": directors,
            "communities": communities,
        }
