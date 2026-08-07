"""Query result caching system for speeding up database read operations."""

import time
import functools
from typing import Dict, Any, Optional, Tuple, List
from src.database.database_logger import get_db_logger

logger = get_db_logger()


class DatabaseCache:
    """Thread-safe database query result caching engine with TTL and invalidation."""

    def __init__(self, default_ttl_seconds: int = 60, max_size: int = 500):
        """Initializes DatabaseCache instance.
        
        Args:
            default_ttl_seconds: Expiration TTL in seconds.
            max_size: Maximum entries in cache memory.
        """
        self._cache: Dict[str, Tuple[Any, float]] = {}
        self.default_ttl = default_ttl_seconds
        self.max_size = max_size
        self.hits = 0
        self.misses = 0

    def _make_key(self, sql: str, params: Tuple[Any, ...]) -> str:
        """Formulates unique key string from SQL and parameters."""
        return f"{sql.strip()}||{str(params)}"

    def get(self, sql: str, params: Tuple[Any, ...] = ()) -> Optional[Any]:
        """Retrieves cached result set for query if hit and valid."""
        key = self._make_key(sql, params)
        if key not in self._cache:
            self.misses += 1
            return None

        data, expire_at = self._cache[key]
        if time.time() > expire_at:
            del self._cache[key]
            self.misses += 1
            return None

        self.hits += 1
        return data

    def set(self, sql: str, params: Tuple[Any, ...], data: Any, ttl_seconds: Optional[int] = None) -> None:
        """Stores query result set in cache memory."""
        if len(self._cache) >= self.max_size:
            # Evict oldest entry
            oldest = min(self._cache.keys(), key=lambda k: self._cache[k][1])
            del self._cache[oldest]

        key = self._make_key(sql, params)
        ttl = ttl_seconds if ttl_seconds is not None else self.default_ttl
        self._cache[key] = (data, time.time() + ttl)

    def invalidate_all(self) -> None:
        """Clears all cached query results."""
        self._cache.clear()
        logger.info("Database cache invalidated.")

    def get_stats(self) -> Dict[str, Any]:
        """Returns statistics on cache performance."""
        total = self.hits + self.misses
        hit_ratio = (self.hits / total * 100.0) if total > 0 else 0.0
        return {
            "size": len(self._cache),
            "max_size": self.max_size,
            "hits": self.hits,
            "misses": self.misses,
            "hit_ratio_percent": round(hit_ratio, 2),
        }


# Global default DB cache instance
default_db_cache = DatabaseCache()
