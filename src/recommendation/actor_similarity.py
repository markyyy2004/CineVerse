"""Shared favorite actor calculator for user similarity evaluation."""

from typing import Set, Any
from src.models.user import User


class ActorSimilarityCalculator:
    """Calculates shared favorite actors between two users."""

    @staticmethod
    def calculate_shared_actors(user1: User, user2: User) -> Set[Any]:
        """Calculates set of shared favorite actor IDs or names."""
        a1 = {str(a).strip().lower() for a in user1.favorite_actors}
        a2 = {str(a).strip().lower() for a in user2.favorite_actors}
        return a1.intersection(a2)
