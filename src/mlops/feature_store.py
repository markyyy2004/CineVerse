"""Feature Store module for online and offline feature storage, retrieval, and refresh."""

import json
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional

import pandas as pd  # type: ignore

from src.mlops.logger import mlops_logger
from src.mlops.cache import default_mlops_cache


class FeatureStore:
    """Manages User and Movie feature vectors for machine learning training and online inference."""

    def __init__(self, store_dir: Optional[Path] = None):
        self.store_dir = store_dir or Path("data/feature_store")
        self.store_dir.mkdir(parents=True, exist_ok=True)

        self.user_features: Dict[str, Dict[str, Any]] = {}
        self.movie_features: Dict[str, Dict[str, Any]] = {}
        self._load_persisted_features()

    def save_user_features(self, df_user_features: pd.DataFrame) -> None:
        """Stores user feature vectors in Feature Store."""
        for _, row in df_user_features.iterrows():
            u_id = str(row["user_id"])
            feat_dict = dict(row)
            feat_dict["updated_at"] = datetime.now().isoformat()
            self.user_features[u_id] = feat_dict
            default_mlops_cache.set(f"feat:user:{u_id}", feat_dict)

        self._persist_features("users")
        mlops_logger.info(f"FeatureStore updated with {len(df_user_features)} user profiles.")

    def save_movie_features(self, df_movie_features: pd.DataFrame) -> None:
        """Stores movie feature vectors in Feature Store."""
        for _, row in df_movie_features.iterrows():
            m_id = str(row["movie_id"])
            feat_dict = dict(row)
            feat_dict["updated_at"] = datetime.now().isoformat()
            self.movie_features[m_id] = feat_dict
            default_mlops_cache.set(f"feat:movie:{m_id}", feat_dict)

        self._persist_features("movies")
        mlops_logger.info(f"FeatureStore updated with {len(df_movie_features)} movie items.")

    def get_user_feature(self, user_id: str) -> Optional[Dict[str, Any]]:
        """Retrieves user feature vector (Online feature serving)."""
        cached = default_mlops_cache.get(f"feat:user:{user_id}")
        if cached:
            return cached
        return self.user_features.get(str(user_id))

    def get_movie_feature(self, movie_id: str) -> Optional[Dict[str, Any]]:
        """Retrieves movie feature vector (Online feature serving)."""
        cached = default_mlops_cache.get(f"feat:movie:{movie_id}")
        if cached:
            return cached
        return self.movie_features.get(str(movie_id))

    def _persist_features(self, entity: str) -> None:
        file_path = self.store_dir / f"{entity}_features.json"
        data = self.user_features if entity == "users" else self.movie_features
        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, default=str)

    def _load_persisted_features(self) -> None:
        for entity in ("users", "movies"):
            file_path = self.store_dir / f"{entity}_features.json"
            if file_path.exists():
                try:
                    with open(file_path, "r", encoding="utf-8") as f:
                        data = json.load(f)
                        if entity == "users":
                            self.user_features = data
                        else:
                            self.movie_features = data
                except Exception as e:
                    mlops_logger.warning(f"Could not load feature store file {file_path}: {e}")


# Global Feature Store instance
default_feature_store = FeatureStore()
