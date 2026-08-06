"""In-memory cache for community recommendations and feed data."""

import time
from typing import Dict, List, Optional, Tuple, Any
from src.community.community_utils import logger


class CommunityCache:
    """Provides query caching for community recommendations and social feeds."""

    def __init__(self, ttl_seconds: int = 300, max_size: int = 1000):
        self.ttl_seconds = ttl_seconds
        self.max_size = max_size
        self._cache: Dict[str, Tuple[List[Any], float]] = {}

    def get(self, cache_key: str) -> Optional[List[Any]]:
        if cache_key not in self._cache:
            return None

        val, timestamp = self._cache[cache_key]
        if time.time() - timestamp > self.ttl_seconds:
            del self._cache[cache_key]
            logger.debug(f"CommunityCache: Expired key '{cache_key}'")
            return None

        logger.debug(f"CommunityCache: Cache hit for key '{cache_key}'")
        return val

    def set(self, cache_key: str, data: List[Any]) -> None:
        if len(self._cache) >= self.max_size:
            oldest_key = min(self._cache.keys(), key=lambda k: self._cache[k][1])
            del self._cache[oldest_key]

        self._cache[cache_key] = (data, time.time())

    def invalidate(self) -> None:
        self._cache.clear()
        logger.info("CommunityCache: Invalidated complete community cache.")
