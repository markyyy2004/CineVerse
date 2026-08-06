"""Search package providing universal entity search, indexing, filtering, caching, and ranking."""

from src.search.engine import SearchEngine
from src.search.search_engine import UniversalSearchEngine
from src.search.movie_search import MovieSearchModule
from src.search.user_search import UserSearchModule
from src.search.actor_search import ActorSearchModule
from src.search.director_search import DirectorSearchModule
from src.search.community_search import CommunitySearchModule
from src.search.genre_search import GenreSearchModule
from src.search.filters import MovieFilter, UserFilter, PersonFilter, CommunityFilter
from src.search.ranking import RankingEngine
from src.search.indexing import IndexManager
from src.search.autocomplete import AutocompleteEngine
from src.search.search_cache import SearchCache
from src.search.search_history import SearchHistory
from src.search.search_statistics import SearchStatistics

__all__ = [
    "SearchEngine",
    "UniversalSearchEngine",
    "MovieSearchModule",
    "UserSearchModule",
    "ActorSearchModule",
    "DirectorSearchModule",
    "CommunitySearchModule",
    "GenreSearchModule",
    "MovieFilter",
    "UserFilter",
    "PersonFilter",
    "CommunityFilter",
    "RankingEngine",
    "IndexManager",
    "AutocompleteEngine",
    "SearchCache",
    "SearchHistory",
    "SearchStatistics",
]
