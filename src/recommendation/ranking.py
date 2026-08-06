"""Deterministic ranking engine sorting user friend recommendation candidates."""

from typing import List
from src.models.user import User
from src.recommendation.similarity_engine import SimilarityBreakdown


class RecommendationRankingEngine:
    """Ranks recommendation candidates using deterministic secondary sort keys."""

    @staticmethod
    def rank_candidates(scored_candidates: List[tuple]) -> List[tuple]:
        """Ranks list of (User, score, breakdown, reasons) tuples.

        Sort order:
        1. Score (descending)
        2. Mutual friends count (descending)
        3. Shared movies count (descending)
        4. Candidate username (ascending/alphabetical)
        """
        def sort_key(item: tuple):
            user: User = item[0]
            score: float = item[1]
            breakdown: SimilarityBreakdown = item[2]
            return (
                -score,
                -len(breakdown.mutual_friends),
                -len(breakdown.shared_movies),
                user.username.lower(),
            )

        return sorted(scored_candidates, key=sort_key)
