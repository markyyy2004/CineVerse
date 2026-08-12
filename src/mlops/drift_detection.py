"""Data and Concept Drift Detection module identifying rating and feature distribution shifts."""

import numpy as np
import pandas as pd  # type: ignore
from typing import Dict, Any, Optional

from src.ml.data_pipeline import MLDataPipeline
from src.mlops.logger import mlops_logger
from src.mlops.mlops_utils import mlops_timer


class DriftDetector:
    """Detects feature and rating distribution shifts between reference baseline and current production data."""

    def __init__(self, drift_threshold: float = 0.05):
        self.drift_threshold = drift_threshold
        self.data_pipeline = MLDataPipeline()

    @mlops_timer
    def detect_drift(self) -> Dict[str, Any]:
        """Calculates Kolmogorov-Smirnov & rating mean shift drift metrics."""
        mlops_logger.info("Executing Data & Concept Drift Analysis...")

        data = self.data_pipeline.load_all_data()
        ratings_df = data["ratings"]

        if ratings_df.empty or len(ratings_df) < 20:
            return {
                "drift_detected": False,
                "confidence": 1.0,
                "p_value": 0.50,
                "rating_mean_shift": 0.0,
                "message": "Insufficient data to compute drift statistics.",
                "retraining_recommended": False,
            }

        # Split into historical baseline (first 50%) and current production (recent 50%)
        half_idx = len(ratings_df) // 2
        baseline_ratings = ratings_df.iloc[:half_idx]["rating"].values
        current_ratings = ratings_df.iloc[half_idx:]["rating"].values

        baseline_mean = float(np.mean(baseline_ratings))
        current_mean = float(np.mean(current_ratings))
        mean_shift = float(abs(current_mean - baseline_mean))

        # Check statistical drift
        from scipy.stats import ks_2samp  # type: ignore
        ks_stat, p_value = ks_2samp(baseline_ratings, current_ratings)

        drift_detected = bool(p_value < self.drift_threshold or mean_shift > 0.25)

        result = {
            "drift_detected": drift_detected,
            "ks_statistic": float(round(ks_stat, 4)),
            "p_value": float(round(p_value, 4)),
            "baseline_mean_rating": round(baseline_mean, 2),
            "current_mean_rating": round(current_mean, 2),
            "rating_mean_shift": round(mean_shift, 4),
            "retraining_recommended": drift_detected,
            "message": "Concept/Data Drift detected. Retraining is recommended!" if drift_detected else "No significant data drift detected.",
        }

        mlops_logger.info(f"Drift Analysis Completed | Drift Detected: {drift_detected} (p-value={p_value:.4f})")
        return result


# Global Drift Detector instance
default_drift_detector = DriftDetector()
