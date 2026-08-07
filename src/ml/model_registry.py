"""Model registry module for persisting, versioning, and loading trained ML models."""

import json
import pickle
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional

from src.ml.ml_utils import logger, timer_decorator


class ModelRegistry:
    """Manages model serialization, versioning, metadata logging, and deserialization using pickle."""

    def __init__(self, registry_dir: Optional[Path] = None):
        """Initializes ModelRegistry directory."""
        self.registry_dir = registry_dir or Path("models")
        self.registry_dir.mkdir(parents=True, exist_ok=True)
        self.metadata_file = self.registry_dir / "registry_metadata.json"

    @timer_decorator
    def save_model(
        self, model_name: str, model_object: Any, metadata: Optional[Dict[str, Any]] = None, version: str = "v1.0"
    ) -> Path:
        """Serializes and saves model object with pickle and updates metadata registry."""
        filename = f"{model_name}_{version}.pkl"
        file_path = self.registry_dir / filename

        with open(file_path, "wb") as f:
            pickle.dump(model_object, f)

        logger.info(f"Persisted model '{model_name}' ({version}) to {file_path}")

        meta = {
            "model_name": model_name,
            "version": version,
            "filename": filename,
            "path": str(file_path),
            "saved_at": datetime.now().isoformat(),
            "custom_metadata": metadata or {},
        }

        self._update_registry_metadata(model_name, meta)
        return file_path

    @timer_decorator
    def load_model(self, model_name: str, version: Optional[str] = None) -> Any:
        """Loads a persisted model from disk by name and version."""
        if version:
            filename = f"{model_name}_{version}.pkl"
            file_path = self.registry_dir / filename
        else:
            metadata = self._get_registry_metadata()
            model_info = metadata.get(model_name)
            if not model_info:
                file_path = self.registry_dir / f"{model_name}.pkl"
                if not file_path.exists():
                    file_path = self.registry_dir / f"{model_name}_v1.0.pkl"
            else:
                file_path = Path(model_info["path"])

        if not file_path.exists():
            raise FileNotFoundError(f"Model file not found for '{model_name}' at path: {file_path}")

        with open(file_path, "rb") as f:
            model = pickle.load(f)

        logger.info(f"Loaded model '{model_name}' successfully from {file_path}")
        return model

    def list_models(self) -> Dict[str, Any]:
        """Returns all registered models and their saved versions."""
        return self._get_registry_metadata()

    def _get_registry_metadata(self) -> Dict[str, Any]:
        if not self.metadata_file.exists():
            return {}
        try:
            with open(self.metadata_file, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return {}

    def _update_registry_metadata(self, model_name: str, meta: Dict[str, Any]) -> None:
        data = self._get_registry_metadata()
        data[model_name] = meta
        with open(self.metadata_file, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)
