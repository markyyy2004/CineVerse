"""Independent search module for querying Actor entities with filters and ranking."""

from typing import List, Optional
from src.models.actor import Actor
from src.search.filters import PersonFilter
from src.search.ranking import RankingEngine
from src.search.search_utils import normalize_query


class ActorSearchModule:
    """Executes search, filtering, and ranking over Actor entity datasets."""

    def __init__(self, actors: Optional[List[Actor]] = None):
        """Initializes module with optional actor dataset list."""
        self._actors: List[Actor] = actors or []

    def set_dataset(self, actors: List[Actor]) -> None:
        """Updates internal actor dataset reference."""
        self._actors = actors

    def search(
        self,
        query: str,
        filters: Optional[PersonFilter] = None,
        sort_by: Optional[str] = "relevance",
    ) -> List[Actor]:
        """Searches actors by name, nationality, birth year, filmography."""
        norm_query = normalize_query(query)
        candidates = self._actors

        if norm_query:
            matched = []
            for a in candidates:
                name_norm = normalize_query(a.name)
                nat_norm = normalize_query(a.nationality)
                if norm_query in name_norm or norm_query in nat_norm or any(tok in name_norm for tok in norm_query.split()):
                    matched.append(a)
            candidates = matched

        if filters:
            candidates = filters.apply_actor(candidates)

        if sort_by == "name":
            candidates.sort(key=lambda a: a.name.lower())
        elif sort_by == "birth_year":
            candidates.sort(key=lambda a: a.birth_year, reverse=True)
        else:
            candidates = RankingEngine.rank_items(
                items=candidates,
                query=query,
                text_extractor=lambda a: a.name,
            )

        return candidates
