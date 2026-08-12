"""Item-Based Collaborative Filtering Model using Item-Item Similarity Matrix."""

import numpy as np
import pandas as pd  # type: ignore
from typing import List, Dict, Any, Optional

from src.ml.ml_utils import logger, timer_decorator, safe_cosine_similarity
from src.ml.preprocessing import Preprocessor


class ItemBasedCFModel:
    """Recommends movies based on item-item similarity derived from historical rating co-occurrences."""

    def __init__(self, k_neighbors: int = 20):
        self.k_neighbors = k_neighbors
        self.item_similarity_matrix: Optional[np.ndarray] = None
        self.rating_matrix: Optional[np.ndarray] = None
        self.preprocessor = Preprocessor()
        self.is_fitted: bool = False

    @timer_decorator
    def fit(self, users_df: pd.DataFrame, movies_df: pd.DataFrame, ratings_df: pd.DataFrame) -> "ItemBasedCFModel":
        """Fits item-item similarity matrix across movie columns."""
        _, _, encoded_ratings = self.preprocessor.fit_transform_ids(users_df, movies_df, ratings_df)
        sparse_mat, dense_mat = self.preprocessor.create_sparse_interaction_matrix(encoded_ratings)

        self.rating_matrix = dense_mat
        self.item_similarity_matrix = safe_cosine_similarity(sparse_mat.T)
        np.fill_diagonal(self.item_similarity_matrix, 0.0)

        self.is_fitted = True
        logger.info(f"ItemBasedCFModel fitted on {self.item_similarity_matrix.shape[0]} items matrix.")
        return self

    def recommend(self, user_id: str, top_n: int = 10, exclude_ids: Optional[List[str]] = None) -> List[Dict[str, Any]]:
        """Generates item-based recommendations for user's watched high-rated items."""
        if not self.is_fitted or self.rating_matrix is None or self.item_similarity_matrix is None:
            return []

        u_idx = self.preprocessor.user2idx.get(str(user_id))
        if u_idx is None:
            return []

        excluded = set(exclude_ids or [])
        user_ratings = self.rating_matrix[u_idx]
        liked_indices = np.where(user_ratings >= 3.5)[0]

        if len(liked_indices) == 0:
            liked_indices = np.where(user_ratings > 0)[0]

        if len(liked_indices) == 0:
            return []

        watched_set = set(np.where(user_ratings > 0)[0])
        candidate_scores: Dict[int, float] = {}

        for m_idx in liked_indices:
            r = user_ratings[m_idx]
            sim_vector = self.item_similarity_matrix[m_idx]
            top_similar_items = np.argsort(sim_vector)[::-1][:self.k_neighbors]

            for target_idx in top_similar_items:
                if target_idx in watched_set:
                    continue
                target_id = self.preprocessor.idx2movie[target_idx]
                if target_id in excluded:
                    continue
                sim = sim_vector[target_idx]
                if sim > 0:
                    candidate_scores[target_idx] = candidate_scores.get(target_idx, 0.0) + sim * r

        sorted_candidates = sorted(candidate_scores.items(), key=lambda x: x[1], reverse=True)[:top_n]
        recs = []
        for m_idx, score in sorted_candidates:
            m_id = self.preprocessor.idx2movie[m_idx]
            recs.append({
                "movie_id": m_id,
                "score": float(score),
                "reason": "Similar to movies you recently enjoyed"
            })

        return recs
