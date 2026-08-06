"""Shared community membership calculator for user similarity evaluation."""

from typing import Set, Any
from src.models.user import User


class CommunitySimilarityCalculator:
    """Calculates shared joined communities between two users."""

    @staticmethod
    def calculate_shared_communities(user1: User, user2: User) -> Set[Any]:
        """Calculates set of shared community IDs."""
        c1 = {str(c) for c in user1.joined_communities}
        c2 = {str(c) for c in user2.joined_communities}
        return c1.intersection(c2)
