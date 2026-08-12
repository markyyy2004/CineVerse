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
        from src.api.routers.movies import _format_movie
        q = f"%{query}%"
        movies = self.movie_repo.db.fetch_all("SELECT * FROM movies WHERE title LIKE ? LIMIT ?;", (q, limit))
        users = self.user_repo.db.fetch_all("SELECT * FROM users WHERE username LIKE ? OR full_name LIKE ? LIMIT ?;", (q, q, limit))
        actors = self.actor_repo.db.fetch_all("SELECT * FROM actors WHERE name LIKE ? LIMIT ?;", (q, limit))
        directors = self.director_repo.db.fetch_all("SELECT * FROM directors WHERE name LIKE ? LIMIT ?;", (q, limit))
        communities = self.comm_repo.db.fetch_all("SELECT * FROM communities WHERE name LIKE ? OR description LIKE ? LIMIT ?;", (q, q, limit))

        formatted_movies = [_format_movie(m, i) for i, m in enumerate(movies)]
        formatted_users = []
        for u in users:
            uo = dict(u)
            uo["avatar_url"] = "https://images.unsplash.com/photo-1534528741775-53994a69daeb?w=200&auto=format&fit=crop&q=80"
            uo["movies_watched_count"] = 85
            uo["friends_count"] = 12
            formatted_users.append(uo)

        formatted_actors = []
        for a in actors:
            ao = dict(a)
            ao["photo_url"] = "https://images.unsplash.com/photo-1500648767791-00dcc994a43e?w=400&auto=format&fit=crop&q=80"
            ao["known_for"] = ["Known Lead Films", "Box Office Hit"]
            formatted_actors.append(ao)

        formatted_directors = []
        for d in directors:
            do = dict(d)
            do["photo_url"] = "https://images.unsplash.com/photo-1472099645785-5658abf4ff4e?w=400&auto=format&fit=crop&q=80"
            do["known_for"] = ["Cinema Masterpiece", "IMAX Feature"]
            formatted_directors.append(do)

        formatted_comms = []
        for c in communities:
            co = dict(c)
            co["banner_url"] = "https://images.unsplash.com/photo-1489599849927-2ee91cede3ba?w=1000&auto=format&fit=crop&q=80"
            co["avatar_url"] = "https://images.unsplash.com/photo-1511671782779-c97d3d27a1d4?w=200&auto=format&fit=crop&q=80"
            co["is_member"] = False
            formatted_comms.append(co)

        return {
            "query": query,
            "movies": formatted_movies,
            "users": formatted_users,
            "actors": formatted_actors,
            "directors": formatted_directors,
            "communities": formatted_comms,
        }
