"""Community analytics computation module for CineVerse platform."""

from typing import List, Dict, Any, Optional
from collections import Counter

from src.models.community import Community
from src.analytics.analytics_utils import calculate_mean, calculate_percentage
from src.utilities.logger import setup_logger

logger = setup_logger(__name__)


class CommunityAnalytics:
    """Computes community growth, engagement, member counts, and category statistics."""

    def __init__(self, communities: List[Community]):
        """Initializes CommunityAnalytics with list of Community objects."""
        self.communities = communities

    def get_total_communities(self) -> int:
        """Returns total community count."""
        return len(self.communities)

    def get_largest_community(self) -> Optional[Community]:
        """Returns community with largest member count."""
        if not self.communities:
            return None
        return max(self.communities, key=lambda c: (c.member_count, len(c.members)))

    def get_fastest_growing_community(self) -> Optional[Community]:
        """Returns fastest growing community (estimated by recent member joins)."""
        if not self.communities:
            return None
        return max(self.communities, key=lambda c: len(c.members))

    def get_most_active_community(self) -> Optional[Community]:
        """Returns community with highest active engagement."""
        if not self.communities:
            return None
        return max(
            self.communities,
            key=lambda c: (len(c.favorite_movies) + len(c.favorite_actors) + len(c.members))
        )

    def get_average_members(self) -> float:
        """Calculates average members count across all communities."""
        if not self.communities:
            return 0.0
        return round(calculate_mean([c.member_count for c in self.communities]), 2)

    def get_most_discussed_community(self) -> Optional[Community]:
        """Returns most discussed community."""
        return self.get_most_active_community()

    def get_top_categories(self, limit: int = 10) -> Dict[str, int]:
        """Returns top categories by community count."""
        counter = Counter([c.category for c in self.communities if c.category])
        return dict(counter.most_common(limit))

    def get_genre_breakdown(self) -> Dict[str, int]:
        """Returns genre focus breakdown across communities."""
        counter: Counter[str] = Counter()
        for c in self.communities:
            for g in c.genres:
                counter[str(g)] += 1
            if c.topic_genre_id:
                counter[str(c.topic_genre_id)] += 1
        return dict(counter)

    def get_all_community_kpis(self) -> Dict[str, Any]:
        """Calculates and aggregates all community metrics into a dictionary."""
        largest = self.get_largest_community()
        growing = self.get_fastest_growing_community()
        active = self.get_most_active_community()

        return {
            "total_communities": self.get_total_communities(),
            "largest_community": largest.name if largest else "N/A",
            "largest_community_members": largest.member_count if largest else 0,
            "fastest_growing_community": growing.name if growing else "N/A",
            "most_active_community": active.name if active else "N/A",
            "average_members": self.get_average_members(),
            "top_categories": self.get_top_categories(5),
            "genre_breakdown": self.get_genre_breakdown(),
        }
