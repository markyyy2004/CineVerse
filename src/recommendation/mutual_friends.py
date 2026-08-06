"""Mutual friend intersection calculator for user recommendation candidates."""

from typing import Set, Any
from src.models.user import User


class MutualFriendsCalculator:
    """Calculates mutual friend intersections between two user profiles."""

    @staticmethod
    def calculate_mutual_friends(user1: User, user2: User) -> Set[Any]:
        """Calculates set of mutual friend user IDs shared by user1 and user2."""
        f1 = {str(f) for f in user1.friends}
        f2 = {str(f) for f in user2.friends}
        return f1.intersection(f2)
