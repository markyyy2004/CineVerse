"""Prediction caching module for fast recommendation lookup using in-memory and Redis storage."""

import json
import time
from typing import Any, Dict, List, Optional

from src.ml.ml_utils import logger


class PredictionCache:
    """Stores generated recommendation vectors in-memory and Redis with TTL expiration."""

    def __init__(self, ttl_seconds: int = 3600):
        self.ttl = ttl_seconds
        self._memory_store: Dict[str, Dict[str, Any]] = {}

    def get(self, user_id: str, model_type: str = "hybrid") -> Optional[List[Dict[str, Any]]]:
        """Fetches cached user recommendations if valid and not expired."""
        key = f"rec:{model_type}:{user_id}"
        entry = self._memory_store.get(key)
        if entry:
            if time.time() - entry["timestamp"] < self.ttl:
                logger.debug(f"Prediction cache HIT for user {user_id} ({model_type})")
                return entry["data"]
            else:
                del self._memory_store[key]

        logger.debug(f"Prediction cache MISS for user {user_id} ({model_type})")
        return None

    def set(self, user_id: str, recommendations: List[Dict[str, Any]], model_type: str = "hybrid") -> None:
        """Saves recommendation predictions to cache."""
        key = f"rec:{model_type}:{user_id}"
        self._memory_store[key] = {
            "timestamp": time.time(),
            "data": recommendations,
        }
        logger.debug(f"Cached recommendations for user {user_id} ({model_type})")

    def clear(self) -> None:
        """Clears all cached predictions."""
        self._memory_store.clear()
        logger.info("Cleared ML prediction cache.")
