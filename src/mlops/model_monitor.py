"""Model Monitor module collecting runtime latency, health status, and operational SLAs."""

from typing import Dict, Any, Optional

from src.mlops.metrics_collector import default_metrics_collector, MetricsCollector
from src.mlops.logger import mlops_logger


class ModelMonitor:
    """Monitors model operational metrics against SLAs (e.g. latency < 100ms, error rate < 1%)."""

    def __init__(self, collector: Optional[MetricsCollector] = None):
        self.collector = collector or default_metrics_collector

    def get_monitoring_report(self) -> Dict[str, Any]:
        """Generates real-time MLOps model monitoring report."""
        summary = self.collector.get_summary_metrics()

        sla_latency_met = summary["avg_latency_ms"] < 100.0
        sla_error_met = summary["error_rate_pct"] < 1.0

        status = "Healthy" if (sla_latency_met and sla_error_met) else "Degraded"

        report = {
            "status": status,
            "metrics": summary,
            "slas": {
                "latency_under_100ms": sla_latency_met,
                "error_rate_under_1pct": sla_error_met,
            },
        }

        mlops_logger.info(f"Model Monitoring Status: {status} | Avg Latency: {summary['avg_latency_ms']}ms")
        return report


# Global Model Monitor instance
default_model_monitor = ModelMonitor()
