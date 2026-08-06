"""In-memory cache for repeating search queries with TTL and invalidation strategy."""

import time
from typing import Any, Dict, Optional, Tuple, List
from src.search.search_utils import logger


class SearchCache:
    """Provides high-performance query caching to minimize repeated execution time."""

    def __init__(self, ttl_seconds: int = 300, max_size: int = 1000):
        """Initializes search cache with TTL in seconds and max size limit."""
        self.ttl_seconds = ttl_seconds
        self.max_size = max_size
        self._cache: Dict[str, Tuple[List[Any], float]] = {}

    def _make_key(self, entity_type: str, query: str, filter_str: str = "") -> str:
        """Generates a unique string cache key."""
        return f"{entity_type}:{query.strip().lower()}:{filter_str}"

    def get(self, entity_type: str, query: str, filter_str: str = "") -> Optional[List[Any]]:
        """Retrieves cached results if key exists and entry has not expired."""
        key = self._make_key(entity_type, query, filter_str)
        if key not in self._cache:
            return None

        results, timestamp = self._cache[key]
        if time.time() - timestamp > self.ttl_seconds:
            # Expired
            del self._cache[key]
            logger.debug(f"SearchCache: Cache expired for key '{key}'")
            return None

        logger.debug(f"SearchCache: Cache hit for key '{key}'")
        return results

    def set(self, entity_type: str, query: str, results: List[Any], filter_str: str = "") -> None:
        """Stores search results in cache, enforcing max size limits."""
        if len(self._cache) >= self.max_size:
            # Simple eviction of oldest item
            oldest_key = min(self._cache.keys(), key=lambda k: self._cache[k][1])
            del self._cache[oldest_key]

        key = self._make_key(entity_type, query, filter_str)
        self._cache[key] = (results, time.time())
        logger.debug(f"SearchCache: Cached results for key '{key}'")

    def invalidate(self, entity_type: Optional[str] = None) -> None:
        """Invalidates entries. If entity_type specified, invalidates matching keys."""
        if entity_type is None:
            self._cache.clear()
            logger.info("SearchCache: Complete cache invalidation.")
        else:
            prefix = f"{entity_type}:"
            keys_to_del = [k for k in self._cache.keys() if k.startswith(prefix)]
            for k in keys_to_del:
                del self._cache[k]
            logger.info(f"SearchCache: Invalidated {len(keys_to_del)} keys for entity '{entity_type}'.")

    def size(self) -> int:
        """Returns total active cached query count."""
        return len(self._cache)
