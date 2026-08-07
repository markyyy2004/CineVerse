"""MLflow compatible Experiment Tracker module for tracking runs, metrics, and hyperparameter artifacts."""

import json
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional

from src.mlops.logger import mlops_logger


class MLOpsExperimentTracker:
    """Tracks training runs, hyperparameters, model evaluation metrics, and system execution metadata."""

    def __init__(self, experiment_name: str = "CineVerse_Recommendation_Engine"):
        self.experiment_name = experiment_name
        self.report_dir = Path("reports")
        self.report_dir.mkdir(parents=True, exist_ok=True)
        self.experiments_file = self.report_dir / "mlflow_experiments.json"

    def log_run(
        self,
        run_name: str,
        parameters: Dict[str, Any],
        metrics: Dict[str, float],
        artifacts: Optional[List[str]] = None,
        tags: Optional[Dict[str, str]] = None,
    ) -> Dict[str, Any]:
        """Logs an experiment run with MLflow schema fields."""
        run_id = f"run_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{run_name}"

        run_data = {
            "run_id": run_id,
            "experiment_name": self.experiment_name,
            "run_name": run_name,
            "timestamp": datetime.now().isoformat(),
            "parameters": parameters,
            "metrics": metrics,
            "artifacts": artifacts or [],
            "tags": tags or {"env": "production", "framework": "scikit-learn"},
        }

        mlops_logger.info(
            f"MLflow Run Logged | Name: {run_name} | ID: {run_id} | "
            f"Precision@10: {metrics.get('Precision@10', 'N/A')} | RMSE: {metrics.get('RMSE', 'N/A')}"
        )

        all_runs = self.list_runs()
        all_runs.append(run_data)

        with open(self.experiments_file, "w", encoding="utf-8") as f:
            json.dump(all_runs, f, indent=2)

        return run_data

    def list_runs(self) -> List[Dict[str, Any]]:
        """Reads all tracked experiment runs."""
        if not self.experiments_file.exists():
            return []
        try:
            with open(self.experiments_file, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return []
