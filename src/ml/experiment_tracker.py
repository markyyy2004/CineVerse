"""Experiment tracking module logging training runs, hyperparameter settings, and performance metrics."""

import json
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional

from src.ml.ml_utils import logger


class ExperimentTracker:
    """Tracks and records machine learning experiment runs, evaluation metrics, and hyperparameter logs."""

    def __init__(self, log_path: Optional[Path] = None):
        """Initializes ExperimentTracker."""
        self.report_dir = Path("reports")
        self.report_dir.mkdir(parents=True, exist_ok=True)
        self.experiments_file = log_path or self.report_dir / "experiments.json"

    def log_experiment(
        self,
        model_name: str,
        hyperparameters: Dict[str, Any],
        metrics: Dict[str, float],
        execution_time_sec: float,
        notes: str = "",
    ) -> Dict[str, Any]:
        """Logs an experiment run into local JSON storage and logger."""
        run_data = {
            "run_id": f"run_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{model_name}",
            "model_name": model_name,
            "timestamp": datetime.now().isoformat(),
            "hyperparameters": hyperparameters,
            "metrics": metrics,
            "execution_time_sec": round(execution_time_sec, 3),
            "notes": notes,
        }

        logger.info(
            f"EXPERIMENT LOGGED | Model: {model_name} | RMSE: {metrics.get('RMSE', 'N/A')} | "
            f"Precision@10: {metrics.get('Precision@10', 'N/A')} | Time: {run_data['execution_time_sec']}s"
        )

        history = self.get_experiments()
        history.append(run_data)

        with open(self.experiments_file, "w", encoding="utf-8") as f:
            json.dump(history, f, indent=2)

        return run_data

    def get_experiments(self) -> List[Dict[str, Any]]:
        """Reads all recorded experiment runs."""
        if not self.experiments_file.exists():
            return []
        try:
            with open(self.experiments_file, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception as e:
            logger.warning(f"Could not parse experiments file: {e}")
            return []
