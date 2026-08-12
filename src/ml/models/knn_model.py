"""K-Nearest Neighbors (KNN) model using cosine similarity for item and user matching."""

import numpy as np
import pandas as pd  # type: ignore
from typing import List, Dict, Any, Optional

from src.ml.ml_utils import logger, timer_decorator, safe_cosine_similarity
from src.ml.preprocessing import Preprocessor


class KNNModel:
    """K-Nearest Neighbors similarity model."""

    def __init__(self, n_neighbors: int = 15):
        self.n_neighbors = n_neighbors
        self.preprocessor = Preprocessor()
        self.dense_matrix: Optional[np.ndarray] = None
        self.item_sim_matrix: Optional[np.ndarray] = None
        self.is_fitted: bool = False

    @timer_decorator
    def fit(self, users_df: pd.DataFrame, movies_df: pd.DataFrame, ratings_df: pd.DataFrame) -> "KNNModel":
        """Fits item similarity matrix."""
        _, _, encoded_ratings = self.preprocessor.fit_transform_ids(users_df, movies_df, ratings_df)
        sparse_mat, dense_mat = self.preprocessor.create_sparse_interaction_matrix(encoded_ratings)

        self.dense_matrix = dense_mat
        self.item_sim_matrix = safe_cosine_similarity(sparse_mat.T)
        np.fill_diagonal(self.item_sim_matrix, 0.0)

        self.is_fitted = True
        logger.info(f"KNNModel fitted on {self.dense_matrix.shape[1]} items matrix.")
        return self

    def get_similar_movies(self, movie_id: str, top_n: int = 10) -> List[Dict[str, Any]]:
        """Returns top-N similar movies based on item cosine distance vectors."""
        if not self.is_fitted or self.item_sim_matrix is None:
            return []

        m_idx = self.preprocessor.movie2idx.get(str(movie_id))
        if m_idx is None:
            return []

        sim_vector = self.item_sim_matrix[m_idx]
        top_indices = np.argsort(sim_vector)[::-1][:top_n]

        results = []
        for idx in top_indices:
            similar_movie_id = self.preprocessor.idx2movie[idx]
            sim_score = float(sim_vector[idx])
            results.append({
                "movie_id": similar_movie_id,
                "score": max(0.0, sim_score),
                "reason": f"KNN Item Similarity ({sim_score:.2f})"
            })

        return results
