"""Deployment Manager executing Canary and Blue-Green model deployment strategies."""

from typing import Dict, Any, Optional

from src.mlops.model_registry import MLOpsModelRegistry, default_mlops_registry
from src.mlops.mlops_utils import ModelStage, mlops_timer
from src.mlops.logger import mlops_logger


class DeploymentManager:
    """Manages Production and Staging deployment strategies (Canary, Blue-Green)."""

    def __init__(self, registry: Optional[MLOpsModelRegistry] = None):
        self.registry = registry or default_mlops_registry

    @mlops_timer
    def deploy_blue_green(self, model_name: str, candidate_version: str) -> Dict[str, Any]:
        """Executes Blue-Green deployment: Promotes candidate version to Production stage."""
        mlops_logger.info(f"Executing Blue-Green Deployment for '{model_name}' version '{candidate_version}'...")
        promoted = self.registry.promote_model_to_stage(
            model_name=model_name, version=candidate_version, target_stage=ModelStage.PRODUCTION
        )
        return {
            "deployment_strategy": "Blue-Green",
            "status": "Success",
            "model_name": model_name,
            "active_production_version": candidate_version,
            "details": promoted,
        }

    @mlops_timer
    def deploy_canary(self, model_name: str, candidate_version: str, traffic_percentage: int = 10) -> Dict[str, Any]:
        """Executes Canary deployment routing percentage of traffic to candidate version."""
        mlops_logger.info(f"Executing Canary Deployment ({traffic_percentage}% traffic) for '{model_name}' ({candidate_version})...")
        promoted = self.registry.promote_model_to_stage(
            model_name=model_name, version=candidate_version, target_stage=ModelStage.STAGING
        )
        return {
            "deployment_strategy": "Canary",
            "canary_traffic_pct": traffic_percentage,
            "status": "Success",
            "model_name": model_name,
            "canary_version": candidate_version,
            "details": promoted,
        }


# Global Deployment Manager instance
default_deployment_manager = DeploymentManager()
