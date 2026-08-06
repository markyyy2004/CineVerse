"""Community statistics calculation module."""

from typing import List, Dict, Any
from src.models.community import Community


class CommunityStatistics:
    """Calculates platform-wide community statistics."""

    @staticmethod
    def get_summary_stats(communities: List[Community]) -> Dict[str, Any]:
        total_communities = len(communities)
        if total_communities == 0:
            return {"total_communities": 0, "average_members": 0.0}

        total_members = sum(c.member_count for c in communities)
        return {
            "total_communities": total_communities,
            "total_memberships": total_members,
            "average_members_per_community": round(total_members / total_communities, 2),
        }
