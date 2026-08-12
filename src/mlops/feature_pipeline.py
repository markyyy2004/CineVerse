"""Feature Pipeline computing and writing user and movie features into Feature Store."""

import pandas as pd  # type: ignore
from typing import Dict, Any, Optional

from src.ml.data_pipeline import MLDataPipeline
from src.ml.feature_engineering import FeatureEngineer
from src.mlops.feature_store import FeatureStore, default_feature_store
from src.mlops.logger import mlops_logger
from src.mlops.mlops_utils import mlops_timer


class FeaturePipeline:
    """Computes feature engineering transformations and updates Feature Store snapshot."""

    def __init__(self, feature_store: Optional[FeatureStore] = None):
        self.feature_store = feature_store or default_feature_store
        self.data_pipeline = MLDataPipeline()
        self.engineer = FeatureEngineer()

    @mlops_timer
    def run_feature_refresh(self) -> Dict[str, int]:
        """Runs feature computation and updates FeatureStore."""
        mlops_logger.info("Executing MLOps Feature Pipeline refresh...")
        data = self.data_pipeline.load_all_data()

        users_df = data["users"]
        movies_df = data["movies"]
        ratings_df = data["ratings"]

        movie_feats = self.engineer.extract_movie_features(movies_df, ratings_df)
        user_feats = self.engineer.extract_user_features(users_df, ratings_df)

        self.feature_store.save_movie_features(movie_feats)
        self.feature_store.save_user_features(user_feats)

        mlops_logger.info("Feature Pipeline refresh completed successfully.")
        return {
            "users_computed": len(user_feats),
            "movies_computed": len(movie_feats),
        }
