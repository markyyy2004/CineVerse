"""Model loader utility providing safe model deserialization and fallback baselines."""

from typing import Any, Optional

from src.ml.model_registry import ModelRegistry
from src.ml.ml_utils import logger


class ModelLoader:
    """Handles loading trained recommendation model instances from disk with graceful fallback handling."""

    def __init__(self, registry: Optional[ModelRegistry] = None):
        self.registry = registry or ModelRegistry()

    def get_model(self, model_name: str, version: Optional[str] = None, fallback_class: Optional[Any] = None) -> Any:
        """Retrieves model instance from registry, or instantiates fallback class if not found."""
        try:
            model = self.registry.load_model(model_name, version=version)
            return model
        except Exception as e:
            logger.warning(f"Could not load persisted model '{model_name}' ({e}). Instantiating fallback instance.")
            if fallback_class:
                return fallback_class()
            raise FileNotFoundError(f"Model '{model_name}' is not trained or registered.")
