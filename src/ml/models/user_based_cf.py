"""User-Based Collaborative Filtering Model using Cosine/Pearson Similarity and K-Nearest Neighbors."""

import numpy as np
import pandas as pd  # type: ignore
from typing import List, Dict, Any, Optional

from src.ml.ml_utils import logger, timer_decorator, safe_cosine_similarity
from src.ml.preprocessing import Preprocessor


class UserBasedCFModel:
    """Predicts ratings and recommends movies based on preferences of similar user neighbors."""

    def __init__(self, k_neighbors: int = 20, min_similarity: float = 0.1):
        self.k_neighbors = k_neighbors
        self.min_similarity = min_similarity
        self.user_similarity_matrix: Optional[np.ndarray] = None
        self.rating_matrix: Optional[np.ndarray] = None
        self.preprocessor = Preprocessor()
        self.is_fitted: bool = False

    @timer_decorator
    def fit(self, users_df: pd.DataFrame, movies_df: pd.DataFrame, ratings_df: pd.DataFrame) -> "UserBasedCFModel":
        """Fits user-user similarity matrix and stores rating interaction matrix."""
        _, _, encoded_ratings = self.preprocessor.fit_transform_ids(users_df, movies_df, ratings_df)
        sparse_mat, dense_mat = self.preprocessor.create_sparse_interaction_matrix(encoded_ratings)

        self.rating_matrix = dense_mat
        self.user_similarity_matrix = safe_cosine_similarity(sparse_mat)
        np.fill_diagonal(self.user_similarity_matrix, 0.0)

        self.is_fitted = True
        logger.info(f"UserBasedCFModel fitted on {self.user_similarity_matrix.shape[0]} users matrix.")
        return self

    def predict_rating(self, user_id: str, movie_id: str) -> float:
        """Predicts rating score for a user-item pair using weighted neighbor average."""
        if not self.is_fitted or self.rating_matrix is None or self.user_similarity_matrix is None:
            return 3.5

        u_idx = self.preprocessor.user2idx.get(str(user_id))
        m_idx = self.preprocessor.movie2idx.get(str(movie_id))

        if u_idx is None or m_idx is None:
            return 3.5

        sim_vector = self.user_similarity_matrix[u_idx]
        item_ratings = self.rating_matrix[:, m_idx]

        rated_user_indices = np.where(item_ratings > 0)[0]
        if len(rated_user_indices) == 0:
            return 3.5

        top_neighbors = rated_user_indices[np.argsort(sim_vector[rated_user_indices])[::-1][:self.k_neighbors]]
        top_sims = sim_vector[top_neighbors]
        top_ratings = item_ratings[top_neighbors]

        valid = top_sims > self.min_similarity
        if not np.any(valid):
            return 3.5

        predicted = np.sum(top_sims[valid] * top_ratings[valid]) / np.sum(top_sims[valid])
        return float(np.clip(predicted, 1.0, 5.0))

    def recommend(self, user_id: str, top_n: int = 10, exclude_ids: Optional[List[str]] = None) -> List[Dict[str, Any]]:
        """Recommends top-N unwatched movies with highest predicted rating from similar users."""
        if not self.is_fitted or self.rating_matrix is None or self.user_similarity_matrix is None:
            return []

        u_idx = self.preprocessor.user2idx.get(str(user_id))
        if u_idx is None:
            return []

        excluded = set(exclude_ids or [])
        watched_indices = set(np.where(self.rating_matrix[u_idx] > 0)[0])

        sim_vector = self.user_similarity_matrix[u_idx]
        top_user_neighbors = np.argsort(sim_vector)[::-1][:self.k_neighbors]

        candidate_scores: Dict[int, float] = {}
        for n_idx in top_user_neighbors:
            sim = sim_vector[n_idx]
            if sim < self.min_similarity:
                continue
            n_ratings = self.rating_matrix[n_idx]
            for m_idx in np.where(n_ratings >= 3.5)[0]:
                if m_idx in watched_indices:
                    continue
                m_id = self.preprocessor.idx2movie[m_idx]
                if m_id in excluded:
                    continue
                candidate_scores[m_idx] = candidate_scores.get(m_idx, 0.0) + sim * n_ratings[m_idx]

        sorted_candidates = sorted(candidate_scores.items(), key=lambda x: x[1], reverse=True)[:top_n]
        recs = []
        for m_idx, score in sorted_candidates:
            m_id = self.preprocessor.idx2movie[m_idx]
            recs.append({
                "movie_id": m_id,
                "score": float(score),
                "reason": "Liked by movie lovers with similar taste to you"
            })

        return recs
