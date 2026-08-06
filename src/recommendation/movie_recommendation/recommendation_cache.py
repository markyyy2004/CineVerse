"""In-memory cache for movie recommendations with TTL and invalidation strategy."""

import time
from typing import Dict, List, Optional, Tuple, Any
from src.recommendation.movie_recommendation.recommendation_utils import logger


class MovieRecommendationCache:
    """Provides query caching for computed movie recommendations."""

    def __init__(self, ttl_seconds: int = 300, max_size: int = 1000):
        self.ttl_seconds = ttl_seconds
        self.max_size = max_size
        self._cache: Dict[str, Tuple[List[Any], float]] = {}

    def _make_key(self, user_id: str, limit: int) -> str:
        return f"movie_rec:{user_id}:{limit}"

    def get(self, user_id: str, limit: int) -> Optional[List[Any]]:
        key = self._make_key(user_id, limit)
        if key not in self._cache:
            return None

        recs, timestamp = self._cache[key]
        if time.time() - timestamp > self.ttl_seconds:
            del self._cache[key]
            logger.debug(f"MovieRecommendationCache: Expired cache for user '{user_id}'")
            return None

        logger.debug(f"MovieRecommendationCache: Cache hit for user '{user_id}'")
        return recs

    def set(self, user_id: str, limit: int, recommendations: List[Any]) -> None:
        if len(self._cache) >= self.max_size:
            oldest_key = min(self._cache.keys(), key=lambda k: self._cache[k][1])
            del self._cache[oldest_key]

        key = self._make_key(user_id, limit)
        self._cache[key] = (recommendations, time.time())
        logger.debug(f"MovieRecommendationCache: Cached {len(recommendations)} movie recs for '{user_id}'")

    def invalidate(self, user_id: Optional[str] = None) -> None:
        if user_id is None:
            self._cache.clear()
            logger.info("MovieRecommendationCache: Complete cache invalidated.")
        else:
            prefix = f"movie_rec:{user_id}:"
            keys_to_del = [k for k in self._cache.keys() if k.startswith(prefix)]
            for k in keys_to_del:
                del self._cache[k]
            logger.info(f"MovieRecommendationCache: Invalidated cache for user '{user_id}'")
