"""Independent search module for querying User entities with filters and ranking."""

from typing import List, Optional
from src.models.user import User
from src.search.filters import UserFilter
from src.search.ranking import RankingEngine
from src.search.search_utils import normalize_query


class UserSearchModule:
    """Executes search, filtering, and ranking over User entity datasets."""

    def __init__(self, users: Optional[List[User]] = None):
        """Initializes module with optional user dataset list."""
        self._users: List[User] = users or []

    def set_dataset(self, users: List[User]) -> None:
        """Updates internal user dataset reference."""
        self._users = users

    def search(
        self,
        query: str,
        filters: Optional[UserFilter] = None,
        sort_by: Optional[str] = "relevance",
    ) -> List[User]:
        """Searches users by username, full name, country, bio, favorite genres.

        Args:
            query: Search query string.
            filters: Optional UserFilter object.
            sort_by: Sorting preference ('relevance', 'social_score', 'username', 'age').

        Returns:
            List[User]: Sorted, filtered list of matching User objects.
        """
        norm_query = normalize_query(query)
        candidates = self._users

        if norm_query:
            matched = []
            for u in candidates:
                uname_norm = normalize_query(u.username)
                fname_norm = normalize_query(u.full_name)
                bio_norm = normalize_query(u.bio)
                country_norm = normalize_query(str(u.country))
                genres_norm = " ".join([normalize_query(str(g)) for g in u.favorite_genres])

                if (
                    norm_query in uname_norm
                    or norm_query in fname_norm
                    or norm_query in bio_norm
                    or norm_query in country_norm
                    or norm_query in genres_norm
                    or any(tok in fname_norm or tok in uname_norm for tok in norm_query.split())
                ):
                    matched.append(u)
            candidates = matched

        # Apply filters
        if filters:
            candidates = filters.apply(candidates)

        # Apply sorting / ranking
        if sort_by == "social_score":
            candidates.sort(key=lambda u: u.social_score, reverse=True)
        elif sort_by == "username":
            candidates.sort(key=lambda u: u.username.lower())
        elif sort_by == "age":
            candidates.sort(key=lambda u: u.age, reverse=True)
        else:
            candidates = RankingEngine.rank_items(
                items=candidates,
                query=query,
                text_extractor=lambda u: f"{u.username} {u.full_name}",
                popularity_extractor=lambda u: u.social_score / 100.0,
            )

        return candidates
