"""Unit tests for MLOps Scheduler."""

import unittest
from src.mlops.scheduler import MLOpsScheduler


class TestMLOpsScheduler(unittest.TestCase):
    """Test suite for MLOpsScheduler."""

    def test_daily_jobs(self):
        scheduler = MLOpsScheduler()
        summary = scheduler.run_daily_jobs()
        self.assertEqual(summary["job_type"], "Daily MLOps Schedule")
        self.assertIn("drift_analysis", summary)


if __name__ == "__main__":
    unittest.main()
