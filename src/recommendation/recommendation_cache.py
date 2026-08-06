"""In-memory recommendation cache with TTL and invalidation strategy."""

import time
from typing import Dict, List, Optional, Tuple, Any
from src.recommendation.people_you_may_know import FriendRecommendation
from src.recommendation.recommendation_utils import logger


class RecommendationCache:
    """Provides caching for computed recommendations to accelerate response times."""

    def __init__(self, ttl_seconds: int = 300, max_size: int = 1000):
        """Initializes recommendation cache."""
        self.ttl_seconds = ttl_seconds
        self.max_size = max_size
        self._cache: Dict[str, Tuple[List[FriendRecommendation], float]] = {}

    def _make_key(self, user_id: str, limit: int) -> str:
        """Generates string cache key."""
        return f"pymk:{user_id}:{limit}"

    def get(self, user_id: str, limit: int) -> Optional[List[FriendRecommendation]]:
        """Retrieves cached recommendation list if not expired."""
        key = self._make_key(user_id, limit)
        if key not in self._cache:
            return None

        recs, timestamp = self._cache[key]
        if time.time() - timestamp > self.ttl_seconds:
            del self._cache[key]
            logger.debug(f"RecommendationCache: Cache expired for user '{user_id}'")
            return None

        logger.debug(f"RecommendationCache: Cache hit for user '{user_id}'")
        return recs

    def set(self, user_id: str, limit: int, recommendations: List[FriendRecommendation]) -> None:
        """Stores recommendation list in cache."""
        if len(self._cache) >= self.max_size:
            oldest_key = min(self._cache.keys(), key=lambda k: self._cache[k][1])
            del self._cache[oldest_key]

        key = self._make_key(user_id, limit)
        self._cache[key] = (recommendations, time.time())
        logger.debug(f"RecommendationCache: Cached {len(recommendations)} recommendations for '{user_id}'")

    def invalidate(self, user_id: Optional[str] = None) -> None:
        """Invalidates cache entries for specific user or all users."""
        if user_id is None:
            self._cache.clear()
            logger.info("RecommendationCache: Complete cache cleared.")
        else:
            prefix = f"pymk:{user_id}:"
            keys_to_del = [k for k in self._cache.keys() if k.startswith(prefix)]
            for k in keys_to_del:
                del self._cache[k]
            logger.info(f"RecommendationCache: Invalidated cache for user '{user_id}'")
