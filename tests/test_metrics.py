"""Unit tests for offline recommendation evaluation metrics."""

import unittest
import numpy as np
from src.ml.metrics import Evaluator


class TestMetrics(unittest.TestCase):
    """Test suite for Evaluator offline metrics."""

    def test_rmse_and_mae(self):
        y_true = np.array([5.0, 4.0, 3.0, 2.0])
        y_pred = np.array([4.0, 4.0, 3.0, 1.0])

        rmse = Evaluator.calculate_rmse(y_true, y_pred)
        mae = Evaluator.calculate_mae(y_true, y_pred)

        self.assertAlmostEqual(rmse, 0.70710678, places=4)
        self.assertAlmostEqual(mae, 0.5, places=4)

    def test_ranking_metrics(self):
        actual = ["m1", "m2", "m3"]
        rec = ["m1", "m4", "m2", "m5"]

        prec = Evaluator.precision_at_k(actual, rec, k=2)
        rec_k = Evaluator.recall_at_k(actual, rec, k=2)
        map_k = Evaluator.average_precision_at_k(actual, rec, k=2)
        ndcg = Evaluator.ndcg_at_k(actual, rec, k=2)

        self.assertEqual(prec, 0.5)
        self.assertAlmostEqual(rec_k, 1.0 / 3.0, places=4)
        self.assertGreater(map_k, 0.0)
        self.assertGreater(ndcg, 0.0)


if __name__ == "__main__":
    unittest.main()
