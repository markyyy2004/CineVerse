"""Production Redis caching client with in-memory fallback for CineVerse."""

import os
import json
import time
import logging
from typing import Any, Optional, Dict

logger = logging.getLogger("cineverse.redis")


class RedisClient:
    """Redis cache manager with automatic in-memory fallback."""

    def __init__(self, host: Optional[str] = None, port: Optional[int] = None, password: Optional[str] = None):
        self.host = host or os.getenv("REDIS_HOST", "localhost")
        self.port = port or int(os.getenv("REDIS_PORT", "6379"))
        self.password = password or os.getenv("REDIS_PASSWORD", "")
        self.redis_instance: Any = None
        self._in_memory_store: Dict[str, Dict[str, Any]] = {}
        self.is_connected = False
        self._connect()

    def _connect(self) -> None:
        """Attempts to connect to Redis server."""
        try:
            import redis # type: ignore
            client = redis.Redis(
                host=self.host,
                port=self.port,
                password=self.password if self.password else None,
                decode_responses=True,
                socket_timeout=2.0,
            )
            client.ping()
            self.redis_instance = client
            self.is_connected = True
            logger.info(f"Connected to Redis server at {self.host}:{self.port}")
        except Exception as e:
            self.is_connected = False
            self.redis_instance = None
            logger.warning(f"Redis connection unavailable ({e}). Operating with in-memory fallback cache.")

    def get(self, key: str) -> Optional[Any]:
        """Retrieves value for key from Redis or in-memory fallback."""
        if self.is_connected and self.redis_instance:
            try:
                val = self.redis_instance.get(key)
                if val is not None:
                    return json.loads(val)
                return None
            except Exception as e:
                logger.error(f"Error fetching key '{key}' from Redis: {e}")

        # Fallback to in-memory store
        item = self._in_memory_store.get(key)
        if item:
            if item["expires_at"] is None or item["expires_at"] > time.time():
                return item["value"]
            else:
                del self._in_memory_store[key]
        return None

    def set(self, key: str, value: Any, ttl_seconds: int = 300) -> bool:
        """Sets value with TTL in Redis or in-memory fallback."""
        try:
            json_val = json.dumps(value)
            if self.is_connected and self.redis_instance:
                self.redis_instance.setex(key, ttl_seconds, json_val)
                return True
        except Exception as e:
            logger.error(f"Error setting key '{key}' in Redis: {e}")

        # Fallback to in-memory store
        expires_at = time.time() + ttl_seconds if ttl_seconds > 0 else None
        self._in_memory_store[key] = {"value": value, "expires_at": expires_at}
        return True

    def delete(self, key: str) -> bool:
        """Deletes key from cache."""
        if self.is_connected and self.redis_instance:
            try:
                self.redis_instance.delete(key)
            except Exception:
                pass
        self._in_memory_store.pop(key, None)
        return True

    def clear(self) -> bool:
        """Clears cache."""
        if self.is_connected and self.redis_instance:
            try:
                self.redis_instance.flushdb()
            except Exception:
                pass
        self._in_memory_store.clear()
        return True

    def health_check(self) -> Dict[str, Any]:
        """Returns cache connection health status."""
        return {
            "status": "connected" if self.is_connected else "in_memory_fallback",
            "type": "redis" if self.is_connected else "memory",
            "host": self.host,
            "port": self.port,
        }


# Default singleton instance
default_redis_client = RedisClient()
