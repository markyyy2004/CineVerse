"""High-level ML recommendation service interface integrating trained models, caching, and explainability."""

from typing import List, Dict, Any, Optional

from src.ml.ml_utils import logger, timer_decorator
from src.ml.data_pipeline import MLDataPipeline
from src.ml.models.hybrid_model import HybridModel
from src.ml.models.popularity_model import PopularityModel
from src.ml.model_registry import ModelRegistry
from src.ml.prediction_cache import PredictionCache


class MLRecommendationService:
    """Service layer serving ML recommendations to API endpoints, CLI, and background services."""

    def __init__(self, registry: Optional[ModelRegistry] = None, cache: Optional[PredictionCache] = None):
        self.registry = registry or ModelRegistry()
        self.cache = cache or PredictionCache(ttl_seconds=3600)
        self.pipeline = MLDataPipeline()

        self._hybrid_model: Optional[HybridModel] = None
        self._data_cache: Optional[Dict[str, Any]] = None

    def _ensure_model_loaded(self) -> HybridModel:
        """Loads fitted hybrid model from registry or trains a default model instance."""
        if self._hybrid_model is not None:
            return self._hybrid_model

        try:
            model = self.registry.load_model("hybrid_model")
            self._hybrid_model = model
            logger.info("MLRecommendationService successfully loaded hybrid_model from registry.")
            return model
        except Exception as e:
            logger.warning(f"Could not load hybrid model from registry ({e}). Auto-training on current data...")
            data = self.pipeline.load_all_data()
            hybrid = HybridModel()
            hybrid.fit(data["users"], data["movies"], data["ratings"])
            self._hybrid_model = hybrid
            self.registry.save_model("hybrid_model", hybrid, version="v1.0")
            return hybrid

    @timer_decorator
    def get_recommendations_for_user(
        self,
        user_id: str,
        top_n: int = 10,
        exclude_ids: Optional[List[str]] = None,
        model_type: str = "hybrid",
        favorite_genres: Optional[List[str]] = None,
    ) -> List[Dict[str, Any]]:
        """Retrieves top-N recommendations for user with caching and explainability."""
        cached = self.cache.get(user_id, model_type=model_type)
        if cached and not exclude_ids:
            return cached[:top_n]

        hybrid = self._ensure_model_loaded()

        if model_type == "content":
            recs = hybrid.content.recommend(user_id=user_id, top_n=top_n, exclude_ids=exclude_ids)
        elif model_type == "user_cf":
            recs = hybrid.user_cf.recommend(user_id=user_id, top_n=top_n, exclude_ids=exclude_ids)
        elif model_type == "item_cf":
            recs = hybrid.item_cf.recommend(user_id=user_id, top_n=top_n, exclude_ids=exclude_ids)
        elif model_type == "svd":
            recs = hybrid.svd.recommend(user_id=user_id, top_n=top_n, exclude_ids=exclude_ids)
        elif model_type == "popularity":
            recs = hybrid.popularity.recommend(user_id=user_id, top_n=top_n, exclude_ids=exclude_ids)
        else:
            recs = hybrid.recommend(user_id=user_id, top_n=top_n, exclude_ids=exclude_ids, favorite_genres=favorite_genres)

        if not recs:
            # Fallback to popularity baseline
            recs = hybrid.popularity.recommend(top_n=top_n, exclude_ids=exclude_ids)

        self.cache.set(user_id, recs, model_type=model_type)
        return recs[:top_n]

    def get_recommendation_explanation(self, user_id: str, movie_id: str) -> Dict[str, Any]:
        """Returns detailed explainable breakdown for a specific movie recommendation."""
        hybrid = self._ensure_model_loaded()
        pred_svd = hybrid.svd.predict_rating(user_id, movie_id)
        pred_ucf = hybrid.user_cf.predict_rating(user_id, movie_id)

        return {
            "user_id": user_id,
            "movie_id": movie_id,
            "predicted_rating": round((pred_svd + pred_ucf) / 2.0, 2),
            "explanation": "High similarity with movies in your viewing history and liked by users with similar cinema taste.",
            "components": {
                "SVD_Predicted_Rating": round(pred_svd, 2),
                "UserCF_Predicted_Rating": round(pred_ucf, 2),
            }
        }


# Global default recommendation service instance
default_ml_service = MLRecommendationService()
