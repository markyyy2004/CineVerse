"""Shared favorite director calculator for user similarity evaluation."""

from typing import Set, Any
from src.models.user import User


class DirectorSimilarityCalculator:
    """Calculates shared favorite directors between two users."""

    @staticmethod
    def calculate_shared_directors(user1: User, user2: User) -> Set[Any]:
        """Calculates set of shared favorite director IDs or names."""
        d1 = {str(d).strip().lower() for d in user1.favorite_directors}
        d2 = {str(d).strip().lower() for d in user2.favorite_directors}
        return d1.intersection(d2)
