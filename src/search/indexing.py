"""In-memory index manager building inverted token lookup maps for ultra-fast searches."""

from typing import Dict, List, Set, Any
from src.search.search_utils import tokenize_query, normalize_query
from src.models.movie import Movie
from src.models.user import User
from src.models.actor import Actor
from src.models.director import Director
from src.models.community import Community


class IndexManager:
    """In-memory inverted index manager supporting fast keyword lookup for CineVerse entities."""

    def __init__(self):
        """Initializes empty token lookup dictionaries."""
        self._movie_index: Dict[str, Set[str]] = {}
        self._user_index: Dict[str, Set[str]] = {}
        self._actor_index: Dict[str, Set[str]] = {}
        self._director_index: Dict[str, Set[str]] = {}
        self._community_index: Dict[str, Set[str]] = {}
        self._genre_index: Dict[str, Set[str]] = {}

        self._movies_by_id: Dict[str, Movie] = {}
        self._users_by_id: Dict[str, User] = {}
        self._actors_by_id: Dict[str, Actor] = {}
        self._directors_by_id: Dict[str, Director] = {}
        self._communities_by_id: Dict[str, Community] = {}

    def _index_tokens(self, index_dict: Dict[str, Set[str]], entity_id: str, text: str) -> None:
        """Tokenizes text and registers entity ID under tokens."""
        tokens = tokenize_query(text)
        for token in tokens:
            if token not in index_dict:
                index_dict[token] = set()
            index_dict[token].add(entity_id)

    def index_movie(self, movie: Movie) -> None:
        """Indexes a single Movie entity."""
        m_id = str(movie.movie_id)
        self._movies_by_id[m_id] = movie

        # Index title, synopsis, studio, country, language
        self._index_tokens(self._movie_index, m_id, movie.title)
        self._index_tokens(self._movie_index, m_id, movie.synopsis)
        if movie.studio_id:
            self._index_tokens(self._movie_index, m_id, str(movie.studio_id))
        for g in movie.genre_ids:
            self._index_tokens(self._movie_index, m_id, str(g))

    def index_user(self, user: User) -> None:
        """Indexes a single User entity."""
        u_id = str(user.id)
        self._users_by_id[u_id] = user

        # Index username, full_name, bio, country, language, genres
        self._index_tokens(self._user_index, u_id, user.username)
        self._index_tokens(self._user_index, u_id, user.full_name)
        self._index_tokens(self._user_index, u_id, user.bio)
        self._index_tokens(self._user_index, u_id, str(user.country))
        for g in user.favorite_genres:
            self._index_tokens(self._user_index, u_id, str(g))

    def index_actor(self, actor: Actor) -> None:
        """Indexes an Actor entity."""
        a_id = str(actor.actor_id)
        self._actors_by_id[a_id] = actor
        self._index_tokens(self._actor_index, a_id, actor.name)
        self._index_tokens(self._actor_index, a_id, actor.nationality)

    def index_director(self, director: Director) -> None:
        """Indexes a Director entity."""
        d_id = str(director.director_id)
        self._directors_by_id[d_id] = director
        self._index_tokens(self._director_index, d_id, director.name)
        self._index_tokens(self._director_index, d_id, director.nationality)
        if director.signature_style:
            self._index_tokens(self._director_index, d_id, director.signature_style)

    def index_community(self, community: Community) -> None:
        """Indexes a Community entity."""
        c_id = str(community.community_id)
        self._communities_by_id[c_id] = community
        self._index_tokens(self._community_index, c_id, community.name)
        self._index_tokens(self._community_index, c_id, community.description)
        if community.topic_genre_id:
            self._index_tokens(self._community_index, c_id, str(community.topic_genre_id))

    def search_movie_ids(self, query: str) -> Set[str]:
        """Returns movie IDs matching query tokens."""
        tokens = tokenize_query(query)
        if not tokens:
            return set(self._movies_by_id.keys())
        results: Set[str] = set()
        for token in tokens:
            matching = {m_id for tok, m_ids in self._movie_index.items() if tok.startswith(token) for m_id in m_ids}
            if not results:
                results = matching
            else:
                results.intersection_update(matching)
        return results

    def search_user_ids(self, query: str) -> Set[str]:
        """Returns user IDs matching query tokens."""
        tokens = tokenize_query(query)
        if not tokens:
            return set(self._users_by_id.keys())
        results: Set[str] = set()
        for token in tokens:
            matching = {u_id for tok, u_ids in self._user_index.items() if tok.startswith(token) for u_id in u_ids}
            if not results:
                results = matching
            else:
                results.intersection_update(matching)
        return results

    def clear(self) -> None:
        """Clears all inverted indexes and object stores."""
        self._movie_index.clear()
        self._user_index.clear()
        self._actor_index.clear()
        self._director_index.clear()
        self._community_index.clear()
        self._genre_index.clear()

        self._movies_by_id.clear()
        self._users_by_id.clear()
        self._actors_by_id.clear()
        self._directors_by_id.clear()
        self._communities_by_id.clear()
