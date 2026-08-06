"""Community Analytics module for calculating growth, active groups, and top discussions."""

from typing import List, Dict, Any
from src.models.community import Community


class CommunityAnalytics:
    """Computes engagement metrics, member growth rates, and top communities."""

    @staticmethod
    def get_most_active_communities(communities: List[Community], limit: int = 10) -> List[Dict[str, Any]]:
        sorted_comms = sorted(communities, key=lambda c: c.member_count, reverse=True)[:limit]
        return [
            {
                "community_id": str(c.community_id),
                "name": c.name,
                "category": c.category,
                "member_count": c.member_count,
            }
            for c in sorted_comms
        ]

    @staticmethod
    def get_category_demographics(communities: List[Community]) -> Dict[str, int]:
        counts: Dict[str, int] = {}
        for c in communities:
            cat = c.category or "General"
            counts[cat] = counts.get(cat, 0) + 1
        return counts
