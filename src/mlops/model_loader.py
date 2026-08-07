"""Dynamic model loader providing zero-downtime hot reloading from MLOpsModelRegistry with fallback."""

import pickle
from pathlib import Path
from typing import Any, Optional

from src.mlops.model_registry import MLOpsModelRegistry, default_mlops_registry
from src.mlops.logger import mlops_logger


class MLOpsModelLoader:
    """Loads active production stage model artifacts from registry with hot-reloading capability."""

    def __init__(self, registry: Optional[MLOpsModelRegistry] = None):
        self.registry = registry or default_mlops_registry
        self.cached_model_version: Optional[str] = None
        self.cached_model_object: Any = None

    def load_active_production_model(self, model_name: str = "hybrid_model") -> Any:
        """Loads and returns active production stage model object with fallback."""
        try:
            prod_info = self.registry.get_production_model_info(model_name)
            if prod_info:
                current_version = prod_info["version"]
                if self.cached_model_object is not None and self.cached_model_version == current_version:
                    return self.cached_model_object

                file_path = Path(prod_info["path"])
                if file_path.exists():
                    with open(file_path, "rb") as f:
                        model_obj = pickle.load(f)

                    self.cached_model_object = model_obj
                    self.cached_model_version = current_version
                    mlops_logger.info(f"Hot-loaded Production Model '{model_name}' version {current_version} into memory.")
                    return model_obj
        except Exception as e:
            mlops_logger.warning(f"Could not load production model from MLOps registry: {e}")

        # Fallback to Phase 15 ModelRegistry or auto-instantiate
        if self.cached_model_object is not None:
            return self.cached_model_object

        from src.ml.model_registry import ModelRegistry
        from src.ml.models.hybrid_model import HybridModel
        from src.ml.data_pipeline import MLDataPipeline

        try:
            model_obj = ModelRegistry().load_model(model_name)
        except Exception:
            data = MLDataPipeline().load_all_data()
            model_obj = HybridModel()
            model_obj.fit(data["users"], data["movies"], data["ratings"])

        self.cached_model_object = model_obj
        self.cached_model_version = "v1.0.0"
        return model_obj
