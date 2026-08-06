"""Master Community Controller unifying community management, search, feed, and recommendations."""

from typing import List, Optional, Dict, Any
from src.models.user import User
from src.models.community import Community

from src.community.community_service import CommunityService
from src.community.community_recommendation import CommunityRecommendationEngine, CommunityRecommendation
from src.community.community_search import CommunitySearch
from src.community.trending_communities import TrendingCommunities
from src.community.community_analytics import CommunityAnalytics
from src.community.community_statistics import CommunityStatistics
from src.community.community_cache import CommunityCache
from src.community.community_history import CommunityHistory
from src.community.community_utils import logger


class CommunityEngine:
    """Master backend community controller orchestrating all community services in CineVerse."""

    def __init__(self, communities: Optional[List[Community]] = None):
        self._communities: List[Community] = communities or []
        self.service = CommunityService(self._communities)
        self.recommendation_engine = CommunityRecommendationEngine()
        self.search_module = CommunitySearch(self._communities)
        self.cache = CommunityCache()
        self.history = CommunityHistory()

        logger.info("CommunityEngine initialized.")

    def set_communities(self, communities: List[Community]) -> None:
        self._communities = communities
        self.service.set_communities(communities)
        self.search_module = CommunitySearch(communities)
        self.cache.invalidate()
        logger.info(f"CommunityEngine: Loaded {len(communities)} communities.")

    def recommend_communities_for_user(self, user: User, limit: int = 5) -> List[CommunityRecommendation]:
        return self.recommendation_engine.recommend(user, self._communities, limit=limit)

    def get_trending_communities(self, limit: int = 10) -> List[Community]:
        return TrendingCommunities.get_trending_communities(self._communities, limit=limit)

    def search_communities(self, query: str, category_filter: Optional[str] = None) -> List[Community]:
        return self.search_module.search(query, category_filter=category_filter)

    def get_community_stats(self) -> Dict[str, Any]:
        return CommunityStatistics.get_summary_stats(self._communities)
