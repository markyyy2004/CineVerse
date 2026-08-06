"""Shared favorite genre calculator for user similarity evaluation."""

from typing import Set, Any
from src.models.user import User


class GenreSimilarityCalculator:
    """Calculates shared favorite genres between two users."""

    @staticmethod
    def calculate_shared_genres(user1: User, user2: User) -> Set[Any]:
        """Calculates set of shared favorite genre IDs or names."""
        g1 = {str(g).strip().lower() for g in user1.favorite_genres}
        g2 = {str(g).strip().lower() for g in user2.favorite_genres}
        return g1.intersection(g2)
