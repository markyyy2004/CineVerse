"""Popularity-based recommendation baseline model."""

import numpy as np
import pandas as pd  # type: ignore
from typing import List, Dict, Any, Optional

from src.ml.ml_utils import logger, timer_decorator


class PopularityModel:
    """Ranks movies using weighted Bayesian rating formula based on vote count and average rating."""

    def __init__(self, m_percentile: float = 0.25):
        self.m_percentile = m_percentile
        self.popular_movies: List[Dict[str, Any]] = []
        self.is_fitted: bool = False

    @timer_decorator
    def fit(self, movies_df: pd.DataFrame, ratings_df: Optional[pd.DataFrame] = None) -> "PopularityModel":
        """Fits popular movies ranking table."""
        df = movies_df.copy()

        if "id" in df.columns:
            df["movie_id"] = df["id"].astype(str)
        else:
            df["movie_id"] = df["movie_id"].astype(str)

        # Aggregate rating metrics if ratings DataFrame is provided
        if ratings_df is not None and not ratings_df.empty:
            r_stats = ratings_df.groupby("movie_id").agg(
                rating_count=("rating", "count"),
                avg_rating=("rating", "mean")
            ).reset_index()
            r_stats["movie_id"] = r_stats["movie_id"].astype(str)
            df = df.merge(r_stats, on="movie_id", how="left")
            df["vote_count"] = df["rating_count"].fillna(df.get("vote_count", 1))
            df["vote_average"] = df["avg_rating"].fillna(df.get("vote_average", 7.0))
        else:
            df["vote_count"] = df.get("vote_count", 10)
            df["vote_average"] = df.get("vote_average", 7.0)

        # Calculate Bayesian Weighted Rating WR = (v/(v+m)) * R + (m/(v+m)) * C
        v = df["vote_count"].values
        R = df["vote_average"].values
        C = float(np.mean(R)) if len(R) > 0 else 7.0
        m = float(np.quantile(v, self.m_percentile)) if len(v) > 0 else 1.0

        wr = (v / (v + m + 1e-6)) * R + (m / (v + m + 1e-6)) * C
        df["score"] = wr

        ranked = df.sort_values(by="score", ascending=False)
        self.popular_movies = []
        for _, row in ranked.iterrows():
            self.popular_movies.append({
                "movie_id": str(row["movie_id"]),
                "title": str(row.get("title", "")),
                "score": float(row["score"]),
                "reason": "Top Popular Movie across CineVerse platform"
            })

        self.is_fitted = True
        logger.info(f"PopularityModel fitted on {len(self.popular_movies)} movies.")
        return self

    def recommend(self, user_id: Optional[str] = None, top_n: int = 10, exclude_ids: Optional[List[str]] = None) -> List[Dict[str, Any]]:
        """Returns top-N popular movie recommendations."""
        if not self.is_fitted:
            raise ValueError("PopularityModel must be fitted before calling recommend().")

        excluded = set(exclude_ids or [])
        recs = [m for m in self.popular_movies if m["movie_id"] not in excluded]
        return recs[:top_n]
