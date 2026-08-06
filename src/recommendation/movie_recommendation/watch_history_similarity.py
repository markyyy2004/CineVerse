"""Jaccard watch history similarity calculator between users."""

from typing import Set, Any
from src.models.user import User


class WatchHistorySimilarityCalculator:
    """Calculates user-to-user watch history similarity using Jaccard index."""

    @staticmethod
    def calculate_jaccard_similarity(user1: User, user2: User) -> float:
        """Calculates Jaccard similarity coefficient between two users' watched movie sets."""
        m1: Set[str] = {str(m) for m in user1.watched_movies}
        m2: Set[str] = {str(m) for m in user2.watched_movies}

        if not m1 or not m2:
            return 0.0

        intersection = len(m1.intersection(m2))
        union = len(m1.union(m2))

        if union == 0:
            return 0.0

        return round(intersection / union, 4)
