"""Independent search module for querying Director entities with filters and ranking."""

from typing import List, Optional
from src.models.director import Director
from src.search.filters import PersonFilter
from src.search.ranking import RankingEngine
from src.search.search_utils import normalize_query


class DirectorSearchModule:
    """Executes search, filtering, and ranking over Director entity datasets."""

    def __init__(self, directors: Optional[List[Director]] = None):
        """Initializes module with optional director dataset list."""
        self._directors: List[Director] = directors or []

    def set_dataset(self, directors: List[Director]) -> None:
        """Updates internal director dataset reference."""
        self._directors = directors

    def search(
        self,
        query: str,
        filters: Optional[PersonFilter] = None,
        sort_by: Optional[str] = "relevance",
    ) -> List[Director]:
        """Searches directors by name, nationality, signature style."""
        norm_query = normalize_query(query)
        candidates = self._directors

        if norm_query:
            matched = []
            for d in candidates:
                name_norm = normalize_query(d.name)
                nat_norm = normalize_query(d.nationality)
                style_norm = normalize_query(d.signature_style)
                if (
                    norm_query in name_norm
                    or norm_query in nat_norm
                    or norm_query in style_norm
                    or any(tok in name_norm for tok in norm_query.split())
                ):
                    matched.append(d)
            candidates = matched

        if filters:
            candidates = filters.apply_director(candidates)

        if sort_by == "name":
            candidates.sort(key=lambda d: d.name.lower())
        elif sort_by == "birth_year":
            candidates.sort(key=lambda d: d.birth_year, reverse=True)
        else:
            candidates = RankingEngine.rank_items(
                items=candidates,
                query=query,
                text_extractor=lambda d: d.name,
            )

        return candidates
