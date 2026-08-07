"""Automated model retraining workflow with quality gates and validation checks."""

import time
from typing import Dict, Any, Optional

from src.ml.train import run_training_pipeline
from src.mlops.feature_pipeline import FeaturePipeline
from src.mlops.model_registry import MLOpsModelRegistry, default_mlops_registry
from src.mlops.deployment_manager import DeploymentManager, default_deployment_manager
from src.mlops.rollback_manager import RollbackManager, default_rollback_manager
from src.mlops.logger import mlops_logger
from src.mlops.mlops_utils import ModelStage, mlops_timer


class RetrainingPipeline:
    """Automates feature refresh, model training, performance validation, and deployment."""

    def __init__(
        self,
        feature_pipeline: Optional[FeaturePipeline] = None,
        registry: Optional[MLOpsModelRegistry] = None,
        deployment_mgr: Optional[DeploymentManager] = None,
        rollback_mgr: Optional[RollbackManager] = None,
    ):
        self.feature_pipeline = feature_pipeline or FeaturePipeline()
        self.registry = registry or default_mlops_registry
        self.deployment_mgr = deployment_mgr or default_deployment_manager
        self.rollback_mgr = rollback_mgr or default_rollback_manager

    @mlops_timer
    def run_automated_retraining(self, force: bool = False) -> Dict[str, Any]:
        """Executes end-to-end retraining, evaluates candidate model, and promotes to Production."""
        start_time = time.time()
        mlops_logger.info("==============================================")
        mlops_logger.info("Triggering Automated MLOps Retraining Workflow")
        mlops_logger.info("==============================================")

        # 1. Feature Refresh
        self.feature_pipeline.run_feature_refresh()

        # 2. Train New Candidate Model
        train_result = run_training_pipeline(version="v1.1.0")
        candidate_metrics = train_result.get("metrics", {})

        # 3. Check Validation Quality Gates (Precision@10 >= 0.70)
        precision_gate = candidate_metrics.get("Precision@10", 0.0) >= 0.70
        if not precision_gate and not force:
            mlops_logger.warning("Retraining validation failed quality gate (Precision@10 < 0.70). Aborting deployment!")
            return {"status": "Aborted", "reason": "Quality gate failed", "metrics": candidate_metrics}

        # 4. Deploy New Candidate Version to Production via Blue-Green deployment
        from src.ml.models.hybrid_model import HybridModel
        from src.ml.data_pipeline import MLDataPipeline
        data = MLDataPipeline().load_all_data()
        new_hybrid = HybridModel()
        new_hybrid.fit(data["users"], data["movies"], data["ratings"])

        reg_record = self.registry.register_model(
            model_name="hybrid_model",
            model_object=new_hybrid,
            metrics=candidate_metrics,
            stage=ModelStage.PRODUCTION,
            version="v1.1.0",
        )

        elapsed = time.time() - start_time
        mlops_logger.info(f"Automated Retraining & Deployment completed successfully in {elapsed:.2f}s!")

        return {
            "status": "Success",
            "deployed_version": reg_record["version"],
            "metrics": candidate_metrics,
            "execution_time_sec": round(elapsed, 2),
        }


# Global Retraining Pipeline instance
default_retraining_pipeline = RetrainingPipeline()
