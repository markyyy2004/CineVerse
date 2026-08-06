"""Independent search module for querying Community entities with filters and ranking."""

from typing import List, Optional
from src.models.community import Community
from src.search.filters import CommunityFilter
from src.search.ranking import RankingEngine
from src.search.search_utils import normalize_query


class CommunitySearchModule:
    """Executes search, filtering, and ranking over Community entity datasets."""

    def __init__(self, communities: Optional[List[Community]] = None):
        """Initializes module with optional community dataset list."""
        self._communities: List[Community] = communities or []

    def set_dataset(self, communities: List[Community]) -> None:
        """Updates internal community dataset reference."""
        self._communities = communities

    def search(
        self,
        query: str,
        filters: Optional[CommunityFilter] = None,
        sort_by: Optional[str] = "relevance",
    ) -> List[Community]:
        """Searches communities by name, description, genre topic."""
        norm_query = normalize_query(query)
        candidates = self._communities

        if norm_query:
            matched = []
            for c in candidates:
                name_norm = normalize_query(c.name)
                desc_norm = normalize_query(c.description)
                genre_norm = normalize_query(str(c.topic_genre_id)) if c.topic_genre_id else ""
                if (
                    norm_query in name_norm
                    or norm_query in desc_norm
                    or norm_query in genre_norm
                    or any(tok in name_norm for tok in norm_query.split())
                ):
                    matched.append(c)
            candidates = matched

        if filters:
            candidates = filters.apply(candidates)

        if sort_by == "members":
            candidates.sort(key=lambda c: c.member_count, reverse=True)
        elif sort_by == "name":
            candidates.sort(key=lambda c: c.name.lower())
        else:
            candidates = RankingEngine.rank_items(
                items=candidates,
                query=query,
                text_extractor=lambda c: c.name,
                popularity_extractor=lambda c: float(c.member_count) / 50.0,
            )

        return candidates
