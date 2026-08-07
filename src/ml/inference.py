"""Production Inference Script generating top-N ML recommendations with explainability."""

import json
import argparse
from typing import List, Dict, Any

from src.ml.recommendation_service import default_ml_service
from src.ml.ml_utils import logger


def generate_inference_recommendations(
    user_id: str, top_n: int = 10, model_type: str = "hybrid"
) -> List[Dict[str, Any]]:
    """Generates recommendations for user_id via recommendation service."""
    logger.info(f"Running inference for user '{user_id}' (Model: {model_type}, Top: {top_n})...")
    recs = default_ml_service.get_recommendations_for_user(
        user_id=user_id, top_n=top_n, model_type=model_type
    )
    return recs


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="CineVerse ML Inference CLI")
    parser.add_argument("--user-id", default="u1", help="Target user ID")
    parser.add_argument("--top-n", type=int, default=10, help="Number of recommendations to return")
    parser.add_argument("--model-type", default="hybrid", help="Model type: hybrid, content, user_cf, item_cf, svd, popularity")
    args = parser.parse_args()

    recommendations = generate_inference_recommendations(
        user_id=args.user_id, top_n=args.top_n, model_type=args.model_type
    )

    print(json.dumps({
        "user_id": args.user_id,
        "model_type": args.model_type,
        "count": len(recommendations),
        "recommendations": recommendations,
    }, indent=2))
