"""Online real-time inference engine serving recommendations in <100ms."""

import time
from typing import List, Dict, Any, Optional

from src.mlops.model_server import default_model_server, ModelServer
from src.mlops.cache import default_mlops_cache, MLOpsCache
from src.mlops.logger import mlops_logger


class OnlineInferenceEngine:
    """Provides ultra-low latency (<100ms) online recommendation predictions."""

    def __init__(self, model_server: Optional[ModelServer] = None, cache: Optional[MLOpsCache] = None):
        self.server = model_server or default_model_server
        self.cache = cache or default_mlops_cache

    def predict_online(
        self, user_id: str, top_n: int = 10, exclude_ids: Optional[List[str]] = None, model_type: str = "hybrid"
    ) -> Dict[str, Any]:
        """Generates real-time recommendation response with latency measurement."""
        start_time = time.time()
        cache_key = f"online_rec:{model_type}:{user_id}"

        # 1. Check Redis / Memory Cache
        cached_recs = self.cache.get(cache_key)
        if cached_recs and not exclude_ids:
            latency_ms = (time.time() - start_time) * 1000.0
            return {
                "user_id": user_id,
                "recommendations": cached_recs[:top_n],
                "latency_ms": round(latency_ms, 2),
                "cache_hit": True,
                "model_version": self.server.loader.cached_model_version or "v1.0.0",
            }

        # 2. Execute Online Model Server Inference
        recs = self.server.predict(user_id=user_id, top_n=top_n, exclude_ids=exclude_ids, model_type=model_type)
        latency_ms = (time.time() - start_time) * 1000.0

        # Cache predictions
        self.cache.set(cache_key, recs, ttl=1800)

        mlops_logger.info(f"OnlineInference served user '{user_id}' in {latency_ms:.2f}ms (Cache Miss)")
        return {
            "user_id": user_id,
            "recommendations": recs,
            "latency_ms": round(latency_ms, 2),
            "cache_hit": False,
            "model_version": self.server.loader.cached_model_version or "v1.0.0",
        }
