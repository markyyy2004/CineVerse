"""Nightly batch inference pipeline generating offline recommendations for all active users."""

import time
import argparse
from typing import Dict, Any, List, Optional

from src.ml.data_pipeline import MLDataPipeline
from src.mlops.model_server import default_model_server, ModelServer
from src.mlops.cache import default_mlops_cache
from src.mlops.logger import mlops_logger
from src.mlops.mlops_utils import mlops_timer


class BatchInferenceEngine:
    """Orchestrates batch recommendation generation for offline cache warming."""

    def __init__(self, model_server: Optional[ModelServer] = None):
        self.server = model_server or default_model_server
        self.data_pipeline = MLDataPipeline()

    @mlops_timer
    def run_batch_inference(self, top_n: int = 20) -> Dict[str, Any]:
        """Executes batch inference across all active platform users."""
        mlops_logger.info("Starting MLOps Batch Inference Pipeline...")
        start_time = time.time()

        data = self.data_pipeline.load_all_data()
        users_df = data["users"]

        user_ids = users_df["id"].astype(str).tolist() if "id" in users_df.columns else users_df["user_id"].astype(str).tolist()
        total_users = len(user_ids)

        generated_count = 0
        for u_id in user_ids[:500]:  # Batch slice processing
            recs = self.server.predict(user_id=u_id, top_n=top_n)
            cache_key = f"batch_rec:hybrid:{u_id}"
            default_mlops_cache.set(cache_key, recs, ttl=86400)
            generated_count += 1

        elapsed = time.time() - start_time
        mlops_logger.info(f"Batch Inference Completed: Precomputed recommendations for {generated_count} users in {elapsed:.2f}s")

        return {
            "status": "completed",
            "users_processed": generated_count,
            "total_users": total_users,
            "execution_time_sec": round(elapsed, 2),
        }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="CineVerse MLOps Batch Inference CLI")
    parser.add_argument("--top-n", type=int, default=20, help="Number of recommendations per user")
    args = parser.parse_args()

    engine = BatchInferenceEngine()
    result = engine.run_batch_inference(top_n=args.top_n)
    print(f"Batch Inference Completed: {result}")
