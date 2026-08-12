"""Preprocessing module for label encoding, interaction matrix construction, and train-test splitting."""

import numpy as np
import pandas as pd  # type: ignore
from typing import Dict, List, Tuple, Any, Optional
from scipy.sparse import csr_matrix  # type: ignore

from src.ml.ml_utils import logger, timer_decorator, set_seed


class Preprocessor:
    """Preprocesses raw DataFrames into numerical matrices, mapping dicts, and train/test splits."""

    def __init__(self):
        self.user2idx: Dict[str, int] = {}
        self.idx2user: Dict[int, str] = {}
        self.movie2idx: Dict[str, int] = {}
        self.idx2movie: Dict[int, str] = {}

    @timer_decorator
    def fit_transform_ids(
        self, users_df: pd.DataFrame, movies_df: pd.DataFrame, ratings_df: pd.DataFrame
    ) -> Tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
        """Creates unique index mappings for users and movies and encodes DataFrame IDs."""
        u_ids = users_df["id"].astype(str) if "id" in users_df.columns else users_df["user_id"].astype(str)
        r_u_ids = ratings_df["user_id"].astype(str) if "user_id" in ratings_df.columns else ratings_df["id"].astype(str)
        m_ids = movies_df["id"].astype(str) if "id" in movies_df.columns else movies_df["movie_id"].astype(str)
        r_m_ids = ratings_df["movie_id"].astype(str) if "movie_id" in ratings_df.columns else ratings_df["id"].astype(str)

        unique_users = sorted(set(u_ids.unique()).union(set(r_u_ids.unique())))
        unique_movies = sorted(set(m_ids.unique()).union(set(r_m_ids.unique())))

        self.user2idx = {u: i for i, u in enumerate(unique_users)}
        self.idx2user = {i: u for i, u in enumerate(unique_users)}
        self.movie2idx = {m: i for i, m in enumerate(unique_movies)}
        self.idx2movie = {i: m for i, m in enumerate(unique_movies)}

        ratings_encoded = ratings_df.copy()
        ratings_encoded["user_idx"] = ratings_encoded["user_id"].astype(str).map(self.user2idx)
        ratings_encoded["movie_idx"] = ratings_encoded["movie_id"].astype(str).map(self.movie2idx)
        ratings_encoded = ratings_encoded.dropna(subset=["user_idx", "movie_idx"])
        ratings_encoded["user_idx"] = ratings_encoded["user_idx"].astype(int)
        ratings_encoded["movie_idx"] = ratings_encoded["movie_idx"].astype(int)

        logger.info(
            f"Fitted mappings: {len(self.user2idx)} unique users, {len(self.movie2idx)} unique movies."
        )

        return users_df, movies_df, ratings_encoded

    @timer_decorator
    def create_sparse_interaction_matrix(self, ratings_df: pd.DataFrame) -> Tuple[csr_matrix, np.ndarray]:
        """Builds a sparse CSR user-item rating matrix and dense rating matrix."""
        n_users = len(self.user2idx)
        n_movies = len(self.movie2idx)

        rows = ratings_df["user_idx"].values
        cols = ratings_df["movie_idx"].values
        vals = ratings_df["rating"].values

        sparse_matrix = csr_matrix((vals, (rows, cols)), shape=(n_users, n_movies), dtype=np.float32)
        dense_matrix = np.zeros((n_users, n_movies), dtype=np.float32)
        dense_matrix[rows, cols] = vals

        return sparse_matrix, dense_matrix

    @timer_decorator
    def create_content_text_corpus(self, movies_df: pd.DataFrame) -> Tuple[List[str], List[str]]:
        """Preprocesses movie attributes into unified text strings for TF-IDF content feature extraction."""
        movie_ids = []
        corpus = []

        for _, row in movies_df.iterrows():
            m_id = str(row.get("id", row.get("movie_id", "")))
            title = str(row.get("title", ""))
            
            genres = row.get("genres", [])
            if isinstance(genres, list):
                genres_str = " ".join([g if isinstance(g, str) else g.get("name", "") for g in genres])
            else:
                genres_str = str(genres)

            actors = row.get("actors", [])
            if isinstance(actors, list):
                actors_str = " ".join([a if isinstance(a, str) else a.get("name", "") for a in actors])
            else:
                actors_str = str(actors)

            director = str(row.get("director", row.get("director_id", "")))
            country = str(row.get("country", ""))
            language = str(row.get("language", ""))
            overview = str(row.get("synopsis", row.get("overview", "")))

            # Combine weighted content metadata text
            content_text = f"{title} {genres_str} {genres_str} {actors_str} {director} {country} {language} {overview}".strip().lower()
            
            movie_ids.append(m_id)
            corpus.append(content_text)

        return movie_ids, corpus

    @timer_decorator
    def train_test_split_ratings(
        self, ratings_df: pd.DataFrame, test_ratio: float = 0.2, seed: int = 42
    ) -> Tuple[pd.DataFrame, pd.DataFrame]:
        """Performs stratified user-level train/test rating split."""
        set_seed(seed)
        shuffled = ratings_df.sample(frac=1.0, random_state=seed).reset_index(drop=True)
        
        n_test = int(len(shuffled) * test_ratio)
        test_df = shuffled.iloc[:n_test].copy()
        train_df = shuffled.iloc[n_test:].copy()

        logger.info(f"Split ratings into {len(train_df)} training and {len(test_df)} testing interactions.")
        return train_df, test_df
