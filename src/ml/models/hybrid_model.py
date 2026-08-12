"""Hybrid Recommendation Engine combining Popularity, Content-Based, CF, SVD, and Cold-Start models."""

import numpy as np
import pandas as pd  # type: ignore
from typing import List, Dict, Any, Optional

from src.ml.ml_utils import logger, timer_decorator, min_max_normalize
from src.ml.models.popularity_model import PopularityModel
from src.ml.models.content_based_model import ContentBasedModel
from src.ml.models.user_based_cf import UserBasedCFModel
from src.ml.models.item_based_cf import ItemBasedCFModel
from src.ml.models.matrix_factorization import MatrixFactorizationModel
from src.ml.models.cold_start_model import ColdStartModel


class HybridModel:
    """Ensemble hybrid recommender combining 6 machine learning recommendation models with configurable weights."""

    def __init__(
        self,
        weights: Optional[Dict[str, float]] = None,
        popularity_model: Optional[PopularityModel] = None,
        content_model: Optional[ContentBasedModel] = None,
        user_cf_model: Optional[UserBasedCFModel] = None,
        item_cf_model: Optional[ItemBasedCFModel] = None,
        svd_model: Optional[MatrixFactorizationModel] = None,
        cold_start_model: Optional[ColdStartModel] = None,
    ):
        # Default model ensemble weights summing to 1.0
        self.weights = weights or {
            "popularity": 0.10,
            "content": 0.25,
            "user_cf": 0.20,
            "item_cf": 0.20,
            "svd": 0.15,
            "cold_start": 0.10,
        }

        self.popularity = popularity_model or PopularityModel()
        self.content = content_model or ContentBasedModel()
        self.user_cf = user_cf_model or UserBasedCFModel()
        self.item_cf = item_cf_model or ItemBasedCFModel()
        self.svd = svd_model or MatrixFactorizationModel()
        self.cold_start = cold_start_model or ColdStartModel()

        self.is_fitted: bool = False

    @timer_decorator
    def fit(self, users_df: pd.DataFrame, movies_df: pd.DataFrame, ratings_df: pd.DataFrame) -> "HybridModel":
        """Fits all sub-models in the hybrid ensemble."""
        logger.info("Training HybridModel ensemble sub-models...")
        self.popularity.fit(movies_df, ratings_df)
        self.content.fit(movies_df, ratings_df)
        self.user_cf.fit(users_df, movies_df, ratings_df)
        self.item_cf.fit(users_df, movies_df, ratings_df)
        self.svd.fit(users_df, movies_df, ratings_df)
        self.cold_start.fit(movies_df, ratings_df)

        self.is_fitted = True
        logger.info("HybridModel ensemble training completed successfully.")
        return self

    def recommend(
        self,
        user_id: str,
        top_n: int = 10,
        exclude_ids: Optional[List[str]] = None,
        favorite_genres: Optional[List[str]] = None,
    ) -> List[Dict[str, Any]]:
        """Generates weighted hybrid ensemble recommendations with explainability metadata."""
        if not self.is_fitted:
            raise ValueError("HybridModel must be fitted before generating recommendations.")

        excluded = set(exclude_ids or [])
        candidates: Dict[str, Dict[str, Any]] = {}

        def accumulate_model_predictions(model_name: str, weight: float, recs: List[Dict[str, Any]]):
            if not recs or weight <= 0.0:
                return
            scores = np.array([r.get("score", 1.0) for r in recs])
            norm_scores = min_max_normalize(scores, target_min=0.1, target_max=1.0)

            for item, norm_s in zip(recs, norm_scores):
                m_id = item["movie_id"]
                if m_id in excluded:
                    continue

                if m_id not in candidates:
                    candidates[m_id] = {
                        "movie_id": m_id,
                        "title": item.get("title", f"Movie #{m_id}"),
                        "final_score": 0.0,
                        "contributing_models": [],
                        "explanations": [],
                    }

                weighted_contrib = weight * norm_s
                candidates[m_id]["final_score"] += weighted_contrib
                candidates[m_id]["contributing_models"].append(model_name)
                if item.get("reason"):
                    candidates[m_id]["explanations"].append(f"{model_name}: {item['reason']}")

        # 1. Popularity predictions
        pop_recs = self.popularity.recommend(top_n=top_n * 3, exclude_ids=list(excluded))
        accumulate_model_predictions("Popularity Baseline", self.weights["popularity"], pop_recs)

        # 2. Content-Based predictions
        content_recs = self.content.recommend(user_id=user_id, top_n=top_n * 3, exclude_ids=list(excluded))
        accumulate_model_predictions("Content-Based Filtering", self.weights["content"], content_recs)

        # 3. User Collaborative Filtering
        user_cf_recs = self.user_cf.recommend(user_id=user_id, top_n=top_n * 3, exclude_ids=list(excluded))
        accumulate_model_predictions("User-User CF", self.weights["user_cf"], user_cf_recs)

        # 4. Item Collaborative Filtering
        item_cf_recs = self.item_cf.recommend(user_id=user_id, top_n=top_n * 3, exclude_ids=list(excluded))
        accumulate_model_predictions("Item-Item CF", self.weights["item_cf"], item_cf_recs)

        # 5. SVD Matrix Factorization
        svd_recs = self.svd.recommend(user_id=user_id, top_n=top_n * 3, exclude_ids=list(excluded))
        accumulate_model_predictions("SVD Matrix Factorization", self.weights["svd"], svd_recs)

        # 6. Cold-Start Strategy if candidate pool is thin
        if len(candidates) < top_n or favorite_genres:
            cs_recs = self.cold_start.recommend_for_new_user(
                favorite_genres=favorite_genres, top_n=top_n * 3, exclude_ids=list(excluded)
            )
            accumulate_model_predictions("Cold-Start Strategy", self.weights["cold_start"], cs_recs)

        # Format final ranked response
        sorted_items = sorted(candidates.values(), key=lambda x: x["final_score"], reverse=True)[:top_n]
        results = []
        for item in sorted_items:
            primary_reason = item["explanations"][0] if item["explanations"] else "Top hybrid match score"
            results.append({
                "movie_id": item["movie_id"],
                "title": item["title"],
                "score": float(round(item["final_score"], 4)),
                "reason": primary_reason,
                "confidence": float(round(min(item["final_score"] * 100.0, 99.9), 1)),
                "algorithms_used": item["contributing_models"],
                "all_explanations": item["explanations"],
            })

        return results
