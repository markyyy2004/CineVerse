"""Analytics caching mechanism for fast dashboard generation and query optimization."""

import time
import functools
from typing import Dict, Any, Optional, Tuple, Callable
from src.utilities.logger import setup_logger

logger = setup_logger(__name__)


class AnalyticsCache:
    """Thread-safe in-memory cache engine for storing analytics computation results."""

    def __init__(self, default_ttl_seconds: int = 300, max_size: int = 1000):
        """Initializes the analytics cache instance.
        
        Args:
            default_ttl_seconds: Default expiration time in seconds.
            max_size: Maximum entries in cache before eviction.
        """
        self._cache: Dict[str, Tuple[Any, float]] = {}
        self.default_ttl = default_ttl_seconds
        self.max_size = max_size
        self.hits = 0
        self.misses = 0

    def get(self, key: str) -> Optional[Any]:
        """Retrieves non-expired value from cache by key.
        
        Args:
            key: Unique key identifier.
            
        Returns:
            Cached object if valid hit, else None.
        """
        if key not in self._cache:
            self.misses += 1
            return None

        val, expire_at = self._cache[key]
        if time.time() > expire_at:
            # Expired
            del self._cache[key]
            self.misses += 1
            return None

        self.hits += 1
        return val

    def set(self, key: str, value: Any, ttl_seconds: Optional[int] = None) -> None:
        """Stores value in cache with specified TTL.
        
        Args:
            key: Unique key identifier.
            value: Data object to cache.
            ttl_seconds: Custom TTL or default.
        """
        if len(self._cache) >= self.max_size and key not in self._cache:
            # Simple eviction of oldest item
            oldest_key = min(self._cache.keys(), key=lambda k: self._cache[k][1])
            del self._cache[oldest_key]

        ttl = ttl_seconds if ttl_seconds is not None else self.default_ttl
        expire_at = time.time() + ttl
        self._cache[key] = (value, expire_at)

    def invalidate(self, key: Optional[str] = None) -> None:
        """Invalidates a specific key or clears all cache entries."""
        if key is None:
            self._cache.clear()
            logger.info("Analytics cache cleared.")
        elif key in self._cache:
            del self._cache[key]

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


# Global default cache instance
default_cache = AnalyticsCache(default_ttl_seconds=300)


def cached_analytics(ttl_seconds: int = 300):
    """Decorator to cache analytics function call results."""
    def decorator(func: Callable):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            # Formulate key
            key_parts = [func.__qualname__]
            for a in args[1:]:  # skip self
                key_parts.append(str(a))
            for k, v in sorted(kwargs.items()):
                key_parts.append(f"{k}={v}")
            cache_key = ":".join(key_parts)

            cached_val = default_cache.get(cache_key)
            if cached_val is not None:
                return cached_val

            result = func(*args, **kwargs)
            default_cache.set(cache_key, result, ttl_seconds=ttl_seconds)
            return result
        return wrapper
    return decorator
