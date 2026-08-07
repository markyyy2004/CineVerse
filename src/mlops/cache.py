"""Redis and in-memory feature and prediction cache for MLOps online inference."""

import json
import time
from typing import Any, Dict, List, Optional

from src.mlops.logger import mlops_logger


class MLOpsCache:
    """Caches precomputed user/movie features and recommendations."""

    def __init__(self, default_ttl_seconds: int = 3600):
        self.default_ttl = default_ttl_seconds
        self._store: Dict[str, Dict[str, Any]] = {}
        self.hits: int = 0
        self.misses: int = 0

    def get(self, key: str) -> Optional[Any]:
        """Retrieves cached item by key."""
        entry = self._store.get(key)
        if entry:
            if time.time() - entry["timestamp"] < entry["ttl"]:
                self.hits += 1
                mlops_logger.debug(f"Cache HIT for key '{key}'")
                return entry["data"]
            else:
                del self._store[key]

        self.misses += 1
        mlops_logger.debug(f"Cache MISS for key '{key}'")
        return None

    def set(self, key: str, value: Any, ttl: Optional[int] = None) -> None:
        """Stores item in cache with TTL."""
        self._store[key] = {
            "timestamp": time.time(),
            "ttl": ttl or self.default_ttl,
            "data": value,
        }

    def get_hit_rate(self) -> float:
        """Calculates cache hit rate percentage."""
        total = self.hits + self.misses
        if total == 0:
            return 100.0
        return round((self.hits / total) * 100.0, 2)

    def clear(self) -> None:
        """Clears cache store."""
        self._store.clear()
        self.hits = 0
        self.misses = 0


# Global MLOps cache instance
default_mlops_cache = MLOpsCache()
