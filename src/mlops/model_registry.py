"""Production MLOps Model Registry managing model stages, lifecycle promotion, and version metadata."""

import json
import pickle
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional

from src.mlops.logger import mlops_logger
from src.mlops.mlops_utils import ModelStage, mlops_timer
from src.mlops.model_versioning import ModelVersioning


class MLOpsModelRegistry:
    """Manages model stage promotions (Staging -> Production -> Archived) and version metadata."""

    def __init__(self, registry_dir: Optional[Path] = None):
        self.registry_dir = registry_dir or Path("models")
        self.registry_dir.mkdir(parents=True, exist_ok=True)
        self.metadata_file = self.registry_dir / "mlops_registry_metadata.json"

    @mlops_timer
    def register_model(
        self,
        model_name: str,
        model_object: Any,
        metrics: Dict[str, float],
        parameters: Optional[Dict[str, Any]] = None,
        stage: ModelStage = ModelStage.STAGING,
        version: Optional[str] = None,
    ) -> Dict[str, Any]:
        """Registers a new model version, serializes artifact, and assigns lifecycle stage."""
        existing_models = self.list_registered_models()
        model_history = existing_models.get(model_name, [])

        if not version:
            if model_history:
                latest_v = model_history[-1]["version"]
                version = ModelVersioning.increment_minor(latest_v)
            else:
                version = "v1.0.0"

        filename = f"{model_name}_{version}.pkl"
        file_path = self.registry_dir / filename

        with open(file_path, "wb") as f:
            pickle.dump(model_object, f)

        record = {
            "model_name": model_name,
            "version": version,
            "filename": filename,
            "path": str(file_path),
            "stage": stage.value if isinstance(stage, ModelStage) else stage,
            "metrics": metrics,
            "parameters": parameters or {},
            "registered_at": datetime.now().isoformat(),
        }

        if model_name not in existing_models:
            existing_models[model_name] = []

        existing_models[model_name].append(record)
        self._write_metadata(existing_models)

        mlops_logger.info(f"Registered model '{model_name}' ({version}) in stage '{record['stage']}'")
        return record

    @mlops_timer
    def promote_model_to_stage(self, model_name: str, version: str, target_stage: ModelStage) -> Dict[str, Any]:
        """Promotes a specified model version to target stage (e.g. Production). Demotes current production model to Archived."""
        models_data = self.list_registered_models()
        history = models_data.get(model_name, [])

        target_record = None
        for record in history:
            if record["version"] == version:
                target_record = record
            elif target_stage == ModelStage.PRODUCTION and record["stage"] == ModelStage.PRODUCTION.value:
                # Archive existing production version
                record["stage"] = ModelStage.ARCHIVED.value
                mlops_logger.info(f"Demoted previous production model '{model_name}' ({record['version']}) to Archived.")

        if not target_record:
            raise FileNotFoundError(f"Model version '{version}' for '{model_name}' not found in registry.")

        target_record["stage"] = target_stage.value if isinstance(target_stage, ModelStage) else target_stage
        self._write_metadata(models_data)

        mlops_logger.info(f"Successfully promoted model '{model_name}' ({version}) to {target_stage.value}")
        return target_record

    def get_production_model_info(self, model_name: str) -> Optional[Dict[str, Any]]:
        """Retrieves active Production stage model record."""
        models_data = self.list_registered_models()
        history = models_data.get(model_name, [])
        for record in reversed(history):
            if record["stage"] == ModelStage.PRODUCTION.value:
                return record
        # Fallback to latest record
        return history[-1] if history else None

    def list_registered_models(self) -> Dict[str, List[Dict[str, Any]]]:
        """Reads complete registry metadata dictionary."""
        if not self.metadata_file.exists():
            return {}
        try:
            with open(self.metadata_file, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return {}

    def _write_metadata(self, data: Dict[str, Any]) -> None:
        with open(self.metadata_file, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)


# Global MLOps model registry instance
default_mlops_registry = MLOpsModelRegistry()
