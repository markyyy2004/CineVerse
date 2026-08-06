"""Independent search module for querying Genre lookup records."""

from typing import List, Dict, Any, Optional
from src.search.ranking import RankingEngine
from src.search.search_utils import normalize_query


class GenreSearchModule:
    """Executes search and ranking over Genre catalog reference objects."""

    def __init__(self, genres: Optional[List[Dict[str, Any]]] = None):
        """Initializes module with genre dictionary dataset."""
        self._genres: List[Dict[str, Any]] = genres or []

    def set_dataset(self, genres: List[Dict[str, Any]]) -> None:
        """Updates internal genre list reference."""
        self._genres = genres

    def search(self, query: str) -> List[Dict[str, Any]]:
        """Searches genres by genre name or ID string."""
        norm_query = normalize_query(query)
        if not norm_query:
            return self._genres

        matched = []
        for g in self._genres:
            g_name = normalize_query(str(g.get("name", g.get("genre_name", ""))))
            g_id = normalize_query(str(g.get("genre_id", g.get("id", ""))))
            if norm_query in g_name or norm_query in g_id:
                matched.append(g)

        return RankingEngine.rank_items(
            items=matched,
            query=query,
            text_extractor=lambda g: str(g.get("name", g.get("genre_name", ""))),
        )
