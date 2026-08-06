"""Deterministic movie recommendation ranking engine."""

from typing import List, Tuple, Dict, Any
from src.models.movie import Movie


class MovieRecommendationRankingEngine:
    """Sorts movie recommendations deterministically."""

    @staticmethod
    def rank_candidates(scored_candidates: List[Tuple[Movie, float, Dict[str, float], List[str]]]) -> List[Tuple[Movie, float, Dict[str, float], List[str]]]:
        """Ranks tuples of (Movie, score, strategy_scores, reasons).

        Sort keys:
        1. Fused Score (descending)
        2. Average Rating (descending)
        3. Release Year (descending)
        4. Movie Title (alphabetical)
        """
        def sort_key(item: Tuple[Movie, float, Dict[str, float], List[str]]):
            movie: Movie = item[0]
            score: float = item[1]
            return (
                -score,
                -movie.average_rating,
                -movie.release_year,
                movie.title.lower(),
            )

        return sorted(scored_candidates, key=sort_key)
