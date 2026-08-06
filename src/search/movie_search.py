"""Independent search module for querying Movie entities with filters and ranking."""

from typing import List, Optional
from src.models.movie import Movie
from src.search.filters import MovieFilter
from src.search.ranking import RankingEngine
from src.search.search_utils import normalize_query


class MovieSearchModule:
    """Executes search, filtering, and ranking over Movie entity datasets."""

    def __init__(self, movies: Optional[List[Movie]] = None):
        """Initializes module with optional movie dataset list."""
        self._movies: List[Movie] = movies or []

    def set_dataset(self, movies: List[Movie]) -> None:
        """Updates internal movie dataset reference."""
        self._movies = movies

    def search(
        self,
        query: str,
        filters: Optional[MovieFilter] = None,
        sort_by: Optional[str] = "relevance",
    ) -> List[Movie]:
        """Searches movies by title, synopsis, director, actors, studio with filtering and ranking.

        Args:
            query: Search query string.
            filters: Optional MovieFilter object.
            sort_by: Sorting preference ('relevance', 'rating', 'year', 'runtime', 'title').

        Returns:
            List[Movie]: Sorted, filtered list of matching Movie objects.
        """
        norm_query = normalize_query(query)
        candidates = self._movies

        if norm_query:
            matched = []
            for m in candidates:
                title_norm = normalize_query(m.title)
                synopsis_norm = normalize_query(m.synopsis)
                studio_norm = normalize_query(m.studio_id)
                genres_norm = " ".join([normalize_query(str(g)) for g in m.genre_ids])

                if (
                    norm_query in title_norm
                    or norm_query in synopsis_norm
                    or norm_query in studio_norm
                    or norm_query in genres_norm
                    or any(tok in title_norm for tok in norm_query.split())
                ):
                    matched.append(m)
            candidates = matched

        # Apply filters
        if filters:
            candidates = filters.apply(candidates)

        # Apply sorting / ranking
        if sort_by == "rating":
            candidates.sort(key=lambda m: m.average_rating, reverse=True)
        elif sort_by == "year":
            candidates.sort(key=lambda m: m.release_year, reverse=True)
        elif sort_by == "runtime":
            candidates.sort(key=lambda m: m.duration_minutes, reverse=True)
        elif sort_by == "title":
            candidates.sort(key=lambda m: m.title.lower())
        else:
            # Default: Relevance Ranking Engine
            candidates = RankingEngine.rank_items(
                items=candidates,
                query=query,
                text_extractor=lambda m: m.title,
                popularity_extractor=lambda m: m.average_rating,
                recency_extractor=lambda m: m.release_year >= 2020,
            )

        return candidates
