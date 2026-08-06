"""Universal Search Controller orchestrating entity search, indexing, caching, and ranking."""

from typing import List, Dict, Any, Optional
from src.models.movie import Movie
from src.models.user import User
from src.models.actor import Actor
from src.models.director import Director
from src.models.community import Community

from src.search.search_utils import logger, measure_execution_time
from src.search.movie_search import MovieSearchModule
from src.search.user_search import UserSearchModule
from src.search.actor_search import ActorSearchModule
from src.search.director_search import DirectorSearchModule
from src.search.community_search import CommunitySearchModule
from src.search.genre_search import GenreSearchModule

from src.search.filters import MovieFilter, UserFilter, PersonFilter, CommunityFilter
from src.search.indexing import IndexManager
from src.search.search_cache import SearchCache
from src.search.search_history import SearchHistory
from src.search.search_statistics import SearchStatistics
from src.search.autocomplete import AutocompleteEngine


class UniversalSearchEngine:
    """Master backend search controller routing queries across all CineVerse entities."""

    def __init__(self):
        """Initializes internal search sub-modules, indexers, cache, and history tracking."""
        self.movie_search = MovieSearchModule()
        self.user_search = UserSearchModule()
        self.actor_search = ActorSearchModule()
        self.director_search = DirectorSearchModule()
        self.community_search = CommunitySearchModule()
        self.genre_search = GenreSearchModule()

        self.index_manager = IndexManager()
        self.cache = SearchCache()
        self.history = SearchHistory()
        self.statistics = SearchStatistics(self.history)
        self.autocomplete_engine = AutocompleteEngine()

        logger.info("UniversalSearchEngine initialized successfully.")

    def load_catalog(
        self,
        movies: Optional[List[Movie]] = None,
        users: Optional[List[User]] = None,
        actors: Optional[List[Actor]] = None,
        directors: Optional[List[Director]] = None,
        communities: Optional[List[Community]] = None,
        genres: Optional[List[Dict[str, Any]]] = None,
    ) -> None:
        """Loads and indexes datasets into sub-modules, autocomplete engine, and in-memory index."""
        if movies:
            self.movie_search.set_dataset(movies)
            for m in movies:
                self.index_manager.index_movie(m)
                self.autocomplete_engine.insert(m.title)

        if users:
            self.user_search.set_dataset(users)
            for u in users:
                self.index_manager.index_user(u)
                self.autocomplete_engine.insert(u.username)
                self.autocomplete_engine.insert(u.full_name)

        if actors:
            self.actor_search.set_dataset(actors)
            for a in actors:
                self.index_manager.index_actor(a)
                self.autocomplete_engine.insert(a.name)

        if directors:
            self.director_search.set_dataset(directors)
            for d in directors:
                self.index_manager.index_director(d)
                self.autocomplete_engine.insert(d.name)

        if communities:
            self.community_search.set_dataset(communities)
            for c in communities:
                self.index_manager.index_community(c)
                self.autocomplete_engine.insert(c.name)

        if genres:
            self.genre_search.set_dataset(genres)
            for g in genres:
                g_name = g.get("name", g.get("genre_name", ""))
                if g_name:
                    self.autocomplete_engine.insert(g_name)

        self.cache.invalidate()
        logger.info("UniversalSearchEngine catalog loaded and indexed.")

    def search_movies(
        self,
        query: str,
        filters: Optional[MovieFilter] = None,
        sort_by: Optional[str] = "relevance",
        user_id: Optional[str] = None,
    ) -> List[Movie]:
        """Searches movies with caching, history recording, and filters."""
        filter_str = str(filters) if filters else ""
        cached = self.cache.get("movie", query, filter_str)
        if cached is not None:
            return cached

        results, exec_time = measure_execution_time(
            self.movie_search.search, query=query, filters=filters, sort_by=sort_by
        )
        self.cache.set("movie", query, results, filter_str)
        self.history.record_search("movie", query, len(results), exec_time, user_id=user_id)
        return results

    def search_users(
        self,
        query: str,
        filters: Optional[UserFilter] = None,
        sort_by: Optional[str] = "relevance",
        user_id: Optional[str] = None,
    ) -> List[User]:
        """Searches users with caching, history recording, and filters."""
        filter_str = str(filters) if filters else ""
        cached = self.cache.get("user", query, filter_str)
        if cached is not None:
            return cached

        results, exec_time = measure_execution_time(
            self.user_search.search, query=query, filters=filters, sort_by=sort_by
        )
        self.cache.set("user", query, results, filter_str)
        self.history.record_search("user", query, len(results), exec_time, user_id=user_id)
        return results

    def search_actors(
        self,
        query: str,
        filters: Optional[PersonFilter] = None,
        sort_by: Optional[str] = "relevance",
        user_id: Optional[str] = None,
    ) -> List[Actor]:
        """Searches actors with caching and history recording."""
        filter_str = str(filters) if filters else ""
        cached = self.cache.get("actor", query, filter_str)
        if cached is not None:
            return cached

        results, exec_time = measure_execution_time(
            self.actor_search.search, query=query, filters=filters, sort_by=sort_by
        )
        self.cache.set("actor", query, results, filter_str)
        self.history.record_search("actor", query, len(results), exec_time, user_id=user_id)
        return results

    def search_directors(
        self,
        query: str,
        filters: Optional[PersonFilter] = None,
        sort_by: Optional[str] = "relevance",
        user_id: Optional[str] = None,
    ) -> List[Director]:
        """Searches directors with caching and history recording."""
        filter_str = str(filters) if filters else ""
        cached = self.cache.get("director", query, filter_str)
        if cached is not None:
            return cached

        results, exec_time = measure_execution_time(
            self.director_search.search, query=query, filters=filters, sort_by=sort_by
        )
        self.cache.set("director", query, results, filter_str)
        self.history.record_search("director", query, len(results), exec_time, user_id=user_id)
        return results

    def search_communities(
        self,
        query: str,
        filters: Optional[CommunityFilter] = None,
        sort_by: Optional[str] = "relevance",
        user_id: Optional[str] = None,
    ) -> List[Community]:
        """Searches communities with caching and history recording."""
        filter_str = str(filters) if filters else ""
        cached = self.cache.get("community", query, filter_str)
        if cached is not None:
            return cached

        results, exec_time = measure_execution_time(
            self.community_search.search, query=query, filters=filters, sort_by=sort_by
        )
        self.cache.set("community", query, results, filter_str)
        self.history.record_search("community", query, len(results), exec_time, user_id=user_id)
        return results

    def search_genres(self, query: str) -> List[Dict[str, Any]]:
        """Searches genres lookup list."""
        return self.genre_search.search(query)

    def universal_search(self, query: str) -> Dict[str, List[Any]]:
        """Performs a multi-entity query search across movies, users, actors, directors, communities."""
        return {
            "movies": self.search_movies(query),
            "users": self.search_users(query),
            "actors": self.search_actors(query),
            "directors": self.search_directors(query),
            "communities": self.search_communities(query),
        }

    def autocomplete(self, prefix: str, limit: int = 5) -> List[str]:
        """Returns autocomplete suggestions for typing query."""
        return self.autocomplete_engine.get_suggestions(prefix, limit=limit)
