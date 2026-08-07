"""Offline Model Evaluation Script calculating ranking and rating metrics."""

import json
import argparse
from pathlib import Path
from typing import Dict, Any

from src.ml.data_pipeline import MLDataPipeline
from src.ml.model_registry import ModelRegistry
from src.ml.metrics import Evaluator
from src.ml.ml_utils import logger, timer_decorator


@timer_decorator
def run_evaluation_pipeline(k: int = 10) -> Dict[str, Any]:
    """Runs comprehensive offline evaluation metrics across trained models."""
    logger.info(f"Starting ML Offline Evaluation Pipeline (K={k})...")

    pipeline = MLDataPipeline()
    data = pipeline.load_all_data()

    ratings_df = data["ratings"]
    movies_df = data["movies"]
    all_movie_ids = [str(m) for m in movies_df["id"].values] if "id" in movies_df.columns else [str(m) for m in movies_df["movie_id"].values]

    registry = ModelRegistry()
    try:
        hybrid = registry.load_model("hybrid_model")
    except Exception:
        logger.warning("Persisted hybrid model not found. Retraining lightweight instance for evaluation...")
        from src.ml.models.hybrid_model import HybridModel
        hybrid = HybridModel()
        hybrid.fit(data["users"], movies_df, ratings_df)

    user_actual: Dict[str, list] = {}
    user_recs: Dict[str, list] = {}

    if not ratings_df.empty:
        high_ratings = ratings_df[ratings_df["rating"] >= 3.5]
        for u_id, group in high_ratings.groupby("user_id"):
            u_str = str(u_id)
            user_actual[u_str] = [str(m) for m in group["movie_id"].values]
            recs = hybrid.recommend(user_id=u_str, top_n=k)
            user_recs[u_str] = [r["movie_id"] for r in recs]

    results = Evaluator.evaluate_top_n(
        user_actual_map=user_actual,
        user_recommendations_map=user_recs,
        all_catalog_items=all_movie_ids,
        k=k,
    )

    report_path = Path("reports/ml_evaluation_report.json")
    report_path.parent.mkdir(parents=True, exist_ok=True)
    with open(report_path, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)

    logger.info(f"Evaluation report written to {report_path}")
    print(f"SUCCESS: Evaluation completed. Results:\n{json.dumps(results, indent=2)}")

    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="CineVerse ML Evaluation CLI")
    parser.add_argument("-k", type=int, default=10, help="Top-K cutoff for ranking evaluation")
    args = parser.parse_args()

    run_evaluation_pipeline(k=args.k)
