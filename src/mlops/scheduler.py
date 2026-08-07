"""MLOps Scheduler running automated retraining, drift detection, and maintenance jobs."""

import time
from typing import Dict, Any, List

from src.mlops.retraining import default_retraining_pipeline
from src.mlops.drift_detection import default_drift_detector
from src.mlops.batch_inference import BatchInferenceEngine
from src.mlops.logger import mlops_logger


class MLOpsScheduler:
    """Schedules and executes periodic MLOps platform jobs."""

    def __init__(self):
        self.jobs_history: List[Dict[str, Any]] = []

    def run_daily_jobs(self) -> Dict[str, Any]:
        """Runs daily automated drift check, batch inference cache warming, and conditional retraining."""
        mlops_logger.info("Executing MLOps Daily Scheduled Jobs...")
        
        # 1. Drift Analysis
        drift_report = default_drift_detector.detect_drift()

        # 2. Batch Inference
        batch_result = BatchInferenceEngine().run_batch_inference(top_n=20)

        # 3. Retraining if drift detected
        retrain_result = None
        if drift_report.get("retraining_recommended"):
            retrain_result = default_retraining_pipeline.run_automated_retraining()

        job_summary = {
            "job_type": "Daily MLOps Schedule",
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
            "drift_analysis": drift_report,
            "batch_inference": batch_result,
            "retraining_result": retrain_result,
        }

        self.jobs_history.append(job_summary)
        mlops_logger.info("Daily MLOps Scheduled Jobs completed.")
        return job_summary


# Global MLOps Scheduler instance
default_mlops_scheduler = MLOpsScheduler()
