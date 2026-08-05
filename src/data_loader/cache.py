"""In-memory cache manager for loaded datasets."""

from typing import Any, Dict, Optional
from src.data_loader.logger import logger


class CacheManager:
    """Manages in-memory caching of loaded datasets to prevent redundant disk I/O."""

    def __init__(self) -> None:
        """Initializes an empty cache store."""
        self._cache: Dict[str, Any] = {}

    def get(self, key: str) -> Optional[Any]:
        """Retrieves a cached dataset by key.

        Args:
            key: Cache lookup key (e.g., 'users', 'movies').

        Returns:
            Cached data object if found, otherwise None.
        """
        data = self._cache.get(key)
        if data is not None:
            logger.debug(f"Cache hit for key: '{key}'")
        else:
            logger.debug(f"Cache miss for key: '{key}'")
        return data

    def set(self, key: str, data: Any) -> None:
        """Stores a dataset in the cache.

        Args:
            key: Cache storage key.
            data: Data payload to store.
        """
        self._cache[key] = data
        logger.info(f"Cached dataset for key: '{key}'")

    def has(self, key: str) -> bool:
        """Checks if a key exists in the cache."""
        return key in self._cache

    def invalidate(self, key: str) -> None:
        """Removes a specific dataset from the cache.

        Args:
            key: Cache key to remove.
        """
        if key in self._cache:
            del self._cache[key]
            logger.info(f"Invalidated cache key: '{key}'")

    def clear(self, key: Optional[str] = None) -> None:
        """Clears a specific key or flushes all cached datasets.

        Args:
            key: Optional cache key. If None, flushes the entire cache.
        """
        if key is not None:
            self.invalidate(key)
        else:
            count = len(self._cache)
            self._cache.clear()
            logger.info(f"Cleared all {count} cached entries.")

    def size(self) -> int:
        """Returns total number of cached datasets."""
        return len(self._cache)
