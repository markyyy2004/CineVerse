"""Dedicated MLOps Model Server handling high-speed online inference requests."""

from typing import List, Dict, Any, Optional

from src.mlops.model_loader import MLOpsModelLoader
from src.mlops.logger import mlops_logger
from src.mlops.mlops_utils import mlops_timer


class ModelServer:
    """High-throughput online inference server serving top-N recommendation predictions."""

    def __init__(self, loader: Optional[MLOpsModelLoader] = None):
        self.loader = loader or MLOpsModelLoader()

    @mlops_timer
    def predict(
        self,
        user_id: str,
        top_n: int = 10,
        exclude_ids: Optional[List[str]] = None,
        model_type: str = "hybrid",
    ) -> List[Dict[str, Any]]:
        """Generates online recommendation predictions from active production model."""
        model = self.loader.load_active_production_model()

        if hasattr(model, "recommend"):
            recs = model.recommend(user_id=user_id, top_n=top_n, exclude_ids=exclude_ids)
        else:
            recs = []

        mlops_logger.info(f"ModelServer served {len(recs)} predictions for user '{user_id}'")
        return recs


# Global Model Server instance
default_model_server = ModelServer()
