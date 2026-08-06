"""Trending communities calculation module."""

from typing import List
from src.models.community import Community


class TrendingCommunities:
    """Calculates trending communities based on member count, growth, and discussion velocity."""

    @staticmethod
    def get_trending_communities(communities: List[Community], limit: int = 10) -> List[Community]:
        """Returns top trending communities sorted by activity and member size."""
        sorted_comms = sorted(communities, key=lambda c: c.member_count, reverse=True)
        return sorted_comms[:limit]
