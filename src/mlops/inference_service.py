"""Unified Inference Service layer routing online and batch recommendation requests."""

from typing import List, Dict, Any, Optional

from src.mlops.online_inference import OnlineInferenceEngine
from src.mlops.batch_inference import BatchInferenceEngine


class InferenceService:
    """Service facade routing online real-time and batch offline inference requests."""

    def __init__(self):
        self.online_engine = OnlineInferenceEngine()
        self.batch_engine = BatchInferenceEngine()

    def get_online_recommendations(
        self, user_id: str, top_n: int = 10, exclude_ids: Optional[List[str]] = None, model_type: str = "hybrid"
    ) -> Dict[str, Any]:
        """Serves online real-time recommendations."""
        return self.online_engine.predict_online(
            user_id=user_id, top_n=top_n, exclude_ids=exclude_ids, model_type=model_type
        )

    def trigger_batch_inference(self, top_n: int = 20) -> Dict[str, Any]:
        """Triggers batch inference job."""
        return self.batch_engine.run_batch_inference(top_n=top_n)


# Global default inference service instance
default_inference_service = InferenceService()
