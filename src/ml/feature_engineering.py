"""Feature engineering module extracting user preference profiles and movie item feature vectors."""

import numpy as np
import pandas as pd  # type: ignore
from typing import Dict, List, Any, Optional

from src.ml.ml_utils import logger, timer_decorator, min_max_normalize


class FeatureEngineer:
    """Computes high-dimensional feature matrices for users and movies."""

    def __init__(self):
        self.user_features_df: pd.DataFrame = pd.DataFrame()
        self.movie_features_df: pd.DataFrame = pd.DataFrame()

    @timer_decorator
    def extract_movie_features(self, movies_df: pd.DataFrame, ratings_df: pd.DataFrame) -> pd.DataFrame:
        """Extracts numerical & categorical feature vectors for movie catalog."""
        records = []

        # Calculate rating aggregated statistics per movie
        if not ratings_df.empty:
            movie_stats = ratings_df.groupby("movie_id").agg(
                rating_count=("rating", "count"),
                avg_rating=("rating", "mean"),
                rating_std=("rating", "std"),
            ).reset_index()
            movie_stats["movie_id"] = movie_stats["movie_id"].astype(str)
            movie_stats["rating_std"] = movie_stats["rating_std"].fillna(0.0)
        else:
            movie_stats = pd.DataFrame(columns=["movie_id", "rating_count", "avg_rating", "rating_std"])

        movie_stats_dict = movie_stats.set_index("movie_id").to_dict("index")

        for _, row in movies_df.iterrows():
            m_id = str(row.get("id", row.get("movie_id", "")))
            stats = movie_stats_dict.get(m_id, {"rating_count": 0, "avg_rating": float(row.get("rating", 7.0)), "rating_std": 0.0})

            runtime = float(row.get("runtime", row.get("duration", 110)))
            vote_count = int(row.get("vote_count", stats["rating_count"]))
            vote_average = float(row.get("vote_average", stats["avg_rating"]))

            # Compute composite popularity & trending metrics
            popularity = float(row.get("popularity", vote_count * 0.1 + vote_average * 0.5))
            trending_score = float(row.get("trending_score", popularity * 1.2))

            records.append({
                "movie_id": m_id,
                "title": str(row.get("title", "")),
                "runtime": runtime,
                "vote_count": vote_count,
                "vote_average": vote_average,
                "popularity_score": popularity,
                "trending_score": trending_score,
                "rating_count": stats["rating_count"],
                "avg_rating": stats["avg_rating"],
            })

        df_features = pd.DataFrame(records)
        if not df_features.empty:
            df_features["norm_popularity"] = min_max_normalize(df_features["popularity_score"].values)
            df_features["norm_rating"] = min_max_normalize(df_features["avg_rating"].values)

        self.movie_features_df = df_features
        logger.info(f"Engineered feature vectors for {len(df_features)} movies.")
        return df_features

    @timer_decorator
    def extract_user_features(
        self, users_df: pd.DataFrame, ratings_df: pd.DataFrame, watchlists_df: Optional[pd.DataFrame] = None
    ) -> pd.DataFrame:
        """Extracts demographic & behavioral user preference profiles."""
        records = []

        if not ratings_df.empty:
            user_stats = ratings_df.groupby("user_id").agg(
                total_ratings=("rating", "count"),
                mean_rating=("rating", "mean"),
                rating_std=("rating", "std"),
            ).reset_index()
            user_stats["user_id"] = user_stats["user_id"].astype(str)
            user_stats["rating_std"] = user_stats["rating_std"].fillna(0.0)
        else:
            user_stats = pd.DataFrame(columns=["user_id", "total_ratings", "mean_rating", "rating_std"])

        user_stats_dict = user_stats.set_index("user_id").to_dict("index")

        for _, row in users_df.iterrows():
            u_id = str(row.get("id", row.get("user_id", "")))
            stats = user_stats_dict.get(u_id, {"total_ratings": 0, "mean_rating": 3.5, "rating_std": 0.0})

            age = float(row.get("age", 28))
            country = str(row.get("country", "US"))
            fav_genres = row.get("favorite_genres", [])
            fav_genres_count = len(fav_genres) if isinstance(fav_genres, list) else 0

            records.append({
                "user_id": u_id,
                "username": str(row.get("username", "")),
                "age": age,
                "country": country,
                "fav_genres_count": fav_genres_count,
                "total_ratings": stats["total_ratings"],
                "mean_rating": stats["mean_rating"],
                "rating_std": stats["rating_std"],
            })

        df_user_feats = pd.DataFrame(records)
        self.user_features_df = df_user_feats
        logger.info(f"Engineered profile feature vectors for {len(df_user_feats)} users.")
        return df_user_feats
