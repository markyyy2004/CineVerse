"""Data Loading and Ingestion Pipeline for CineVerse Machine Learning Subsystem."""

import pandas as pd  # type: ignore
from typing import Dict, Any, Tuple, Optional
from pathlib import Path

from src.data_loader.loader import DataLoader
from src.database.database_manager import DatabaseManager, default_db_manager
from src.ml.ml_utils import logger, timer_decorator


class MLDataPipeline:
    """Ingests, structures, and validates datasets from database or JSON files for machine learning modeling."""

    def __init__(self, db_manager: Optional[DatabaseManager] = None, data_dir: Optional[Path] = None):
        """Initializes DataPipeline with database manager or file loader fallback."""
        self.db = db_manager or default_db_manager
        self.loader = DataLoader(data_dir=data_dir)

    @timer_decorator
    def load_all_data(self) -> Dict[str, pd.DataFrame]:
        """Loads users, movies, ratings, reviews, watchlists, genres, actors, directors into DataFrames."""
        logger.info("Loading dataset tables for ML training pipeline...")

        # 1. Attempt database extraction
        try:
            users_records = self.db.fetch_all("SELECT * FROM users;")
            movies_records = self.db.fetch_all("SELECT * FROM movies;")
            ratings_records = self.db.fetch_all("SELECT * FROM ratings;")
            reviews_records = self.db.fetch_all("SELECT * FROM reviews;")
            watchlists_records = self.db.fetch_all("SELECT * FROM watchlists;")
        except Exception as e:
            logger.warning(f"Database query failed, falling back to JSON loader: {e}")
            users_records, movies_records, ratings_records, reviews_records, watchlists_records = [], [], [], [], []

        # 2. Fallback to raw JSON files if database has insufficient records
        if not movies_records or len(movies_records) < 5:
            logger.info("Reading raw JSON dataset files from data directory...")
            users_records = self.loader.load_json("users.json")
            movies_records = self.loader.load_json("movies.json")
            ratings_records = self.loader.load_json("ratings.json")
            reviews_records = self.loader.load_json("reviews.json")
            watchlists_records = self.loader.load_json("watchlists.json")

        users_df = pd.DataFrame(users_records)
        movies_df = pd.DataFrame(movies_records)
        ratings_df = pd.DataFrame(ratings_records)
        reviews_df = pd.DataFrame(reviews_records)
        watchlists_df = pd.DataFrame(watchlists_records)

        # Build combined interactions DataFrame
        interaction_dfs = []
        if not ratings_df.empty:
            df_r = ratings_df[["user_id", "movie_id", "rating"]].copy()
            interaction_dfs.append(df_r)

        if not reviews_df.empty and "rating" in reviews_df.columns:
            df_rev = reviews_df[["user_id", "movie_id", "rating"]].dropna().copy()
            interaction_dfs.append(df_rev)

        if interaction_dfs:
            combined_ratings_df = pd.concat(interaction_dfs, ignore_index=True)
            combined_ratings_df["rating"] = pd.to_numeric(combined_ratings_df["rating"], errors="coerce")
            combined_ratings_df = combined_ratings_df.dropna(subset=["user_id", "movie_id", "rating"])
            combined_ratings_df = combined_ratings_df.groupby(["user_id", "movie_id"], as_index=False).mean()
        else:
            combined_ratings_df = pd.DataFrame(columns=["user_id", "movie_id", "rating"])

        logger.info(
            f"Data pipeline loaded: {len(users_df)} users, {len(movies_df)} movies, "
            f"{len(combined_ratings_df)} rating interactions."
        )

        return {
            "users": users_df,
            "movies": movies_df,
            "ratings": combined_ratings_df,
            "reviews": reviews_df,
            "watchlists": watchlists_df,
        }
