"""Unit tests for MLOps Model Monitoring."""

import unittest
from src.mlops.model_monitor import ModelMonitor
from src.mlops.metrics_collector import MetricsCollector


class TestModelMonitor(unittest.TestCase):
    """Test suite for ModelMonitor and MetricsCollector."""

    def test_metrics_collection_and_monitoring(self):
        collector = MetricsCollector()
        collector.record_prediction(latency_ms=15.5, error=False)
        collector.record_prediction(latency_ms=22.0, error=False)

        monitor = ModelMonitor(collector=collector)
        report = monitor.get_monitoring_report()

        self.assertEqual(report["status"], "Healthy")
        self.assertAlmostEqual(report["metrics"]["avg_latency_ms"], 18.75)


if __name__ == "__main__":
    unittest.main()
