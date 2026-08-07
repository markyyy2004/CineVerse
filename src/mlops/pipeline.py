"""Central MLOps Pipeline Orchestrator uniting feature pipeline, training, registry, and serving."""

from typing import Dict, Any

from src.mlops.feature_pipeline import FeaturePipeline
from src.mlops.retraining import RetrainingPipeline
from src.mlops.drift_detection import DriftDetector
from src.mlops.model_monitor import ModelMonitor
from src.mlops.logger import mlops_logger


class MLOpsPipeline:
    """Master MLOps Platform Orchestrator."""

    def __init__(self):
        self.feature_pipeline = FeaturePipeline()
        self.retraining_pipeline = RetrainingPipeline()
        self.drift_detector = DriftDetector()
        self.model_monitor = ModelMonitor()

    def run_full_mlops_cycle(self) -> Dict[str, Any]:
        """Executes full end-to-end MLOps lifecycle cycle."""
        mlops_logger.info("Starting Master MLOps Cycle Execution...")

        feat_res = self.feature_pipeline.run_feature_refresh()
        retrain_res = self.retraining_pipeline.run_automated_retraining(force=True)
        drift_res = self.drift_detector.detect_drift()
        monitor_res = self.model_monitor.get_monitoring_report()

        mlops_logger.info("Master MLOps Cycle Execution Completed Successfully!")
        return {
            "feature_refresh": feat_res,
            "training_and_deployment": retrain_res,
            "drift_detection": drift_res,
            "monitoring_report": monitor_res,
        }


if __name__ == "__main__":
    pipeline = MLOpsPipeline()
    result = pipeline.run_full_mlops_cycle()
    import json
    print(json.dumps(result, indent=2))
