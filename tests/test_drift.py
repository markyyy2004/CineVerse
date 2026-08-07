"""Unit tests for Data and Concept Drift Detection."""

import unittest
from src.mlops.drift_detection import DriftDetector


class TestDriftDetection(unittest.TestCase):
    """Test suite for DriftDetector."""

    def test_detect_drift(self):
        detector = DriftDetector()
        report = detector.detect_drift()
        self.assertIn("drift_detected", report)
        self.assertIn("retraining_recommended", report)


if __name__ == "__main__":
    unittest.main()
