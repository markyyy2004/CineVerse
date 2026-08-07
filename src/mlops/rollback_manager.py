"""Rollback Manager handling automated model rollback to previous production version."""

from typing import Dict, Any, Optional

from src.mlops.model_registry import MLOpsModelRegistry, default_mlops_registry
from src.mlops.mlops_utils import ModelStage, mlops_timer
from src.mlops.logger import mlops_logger


class RollbackManager:
    """Reverts production deployment to previous stable version if candidate model degrades metrics."""

    def __init__(self, registry: Optional[MLOpsModelRegistry] = None):
        self.registry = registry or default_mlops_registry

    @mlops_timer
    def rollback_model(self, model_name: str = "hybrid_model") -> Dict[str, Any]:
        """Rolls back production model to previous version in registry history."""
        models = self.registry.list_registered_models()
        history = models.get(model_name, [])

        if len(history) < 2:
            raise ValueError(f"Cannot rollback '{model_name}': insufficient version history in registry.")

        current_prod = history[-1]
        previous_version = history[-2]["version"]

        mlops_logger.warning(f"Initiating EMERGENCY ROLLBACK for '{model_name}' to version {previous_version}...")
        rollback_record = self.registry.promote_model_to_stage(
            model_name=model_name, version=previous_version, target_stage=ModelStage.PRODUCTION
        )

        mlops_logger.info(f"Rollback completed! Model '{model_name}' restored to {previous_version}")
        return {
            "status": "Rolled Back",
            "model_name": model_name,
            "restored_version": previous_version,
            "demoted_version": current_prod["version"],
            "details": rollback_record,
        }


# Global Rollback Manager instance
default_rollback_manager = RollbackManager()
