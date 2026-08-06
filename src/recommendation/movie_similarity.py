"""Shared watch history movie calculator for user similarity evaluation."""

from typing import Set, Any
from src.models.user import User


class MovieSimilarityCalculator:
    """Calculates shared watched movies between two users."""

    @staticmethod
    def calculate_shared_movies(user1: User, user2: User) -> Set[Any]:
        """Calculates set of shared watched movie IDs."""
        m1 = {str(m) for m in user1.watched_movies}
        m2 = {str(m) for m in user2.watched_movies}
        return m1.intersection(m2)
