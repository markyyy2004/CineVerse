"""Metrics Collector exposing Prometheus MLOps metrics for model monitoring."""

import time
from typing import Dict, Any

from src.mlops.cache import default_mlops_cache


class MetricsCollector:
    """Collects prediction latency, throughput, error rate, and cache hit metrics."""

    def __init__(self):
        self.prediction_count: int = 0
        self.error_count: int = 0
        self.latencies_ms: list = []

    def record_prediction(self, latency_ms: float, error: bool = False) -> None:
        """Records prediction latency and status."""
        self.prediction_count += 1
        if error:
            self.error_count += 1
        self.latencies_ms.append(latency_ms)
        if len(self.latencies_ms) > 1000:
            self.latencies_ms.pop(0)

    def get_summary_metrics(self) -> Dict[str, Any]:
        """Calculates aggregated metrics summary."""
        avg_latency = float(sum(self.latencies_ms) / max(1, len(self.latencies_ms)))
        p95_latency = float(sorted(self.latencies_ms)[int(len(self.latencies_ms) * 0.95)]) if self.latencies_ms else 0.0

        error_rate = float((self.error_count / max(1, self.prediction_count)) * 100.0)
        cache_hit_rate = default_mlops_cache.get_hit_rate()

        return {
            "total_predictions": self.prediction_count,
            "total_errors": self.error_count,
            "error_rate_pct": round(error_rate, 2),
            "avg_latency_ms": round(avg_latency, 2),
            "p95_latency_ms": round(p95_latency, 2),
            "cache_hit_rate_pct": cache_hit_rate,
        }


# Global metrics collector instance
default_metrics_collector = MetricsCollector()
