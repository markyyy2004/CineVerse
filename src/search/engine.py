"""Search Engine wrapper maintaining backward compatibility while powering search via UniversalSearchEngine."""

from typing import List, Optional, Dict, Any
from src.models.movie import Movie
from src.models.actor import Actor
from src.models.director import Director
from src.models.user import User
from src.models.community import Community
from src.search.search_engine import UniversalSearchEngine


class SearchEngine:
    """Provides high-performance search capabilities across movies, users, actors, directors, and communities."""

    def __init__(self):
        """Initializes the backend search controller engine."""
        self._universal_engine = UniversalSearchEngine()

    def load_catalog(
        self,
        movies: Optional[List[Movie]] = None,
        users: Optional[List[User]] = None,
        actors: Optional[List[Actor]] = None,
        directors: Optional[List[Director]] = None,
        communities: Optional[List[Community]] = None,
        genres: Optional[List[Dict[str, Any]]] = None,
    ) -> None:
        """Loads and indexes entities into search engine."""
        self._universal_engine.load_catalog(
            movies=movies,
            users=users,
            actors=actors,
            directors=directors,
            communities=communities,
            genres=genres,
        )

    def search_movies(self, query: str, genre_filter: Optional[str] = None) -> List[Movie]:
        """Searches movies by title or synopsis with optional genre filtering."""
        from src.search.filters import MovieFilter

        filters = MovieFilter(genre_id=genre_filter) if genre_filter else None
        return self._universal_engine.search_movies(query, filters=filters)

    def search_actors(self, query: str) -> List[Actor]:
        """Searches actors by name."""
        return self._universal_engine.search_actors(query)

    def search_directors(self, query: str) -> List[Director]:
        """Searches directors by name."""
        return self._universal_engine.search_directors(query)

    def search_users(self, query: str) -> List[User]:
        """Searches users by handle or full name."""
        return self._universal_engine.search_users(query)

    def search_communities(self, query: str) -> List[Community]:
        """Searches communities by name or description."""
        return self._universal_engine.search_communities(query)
