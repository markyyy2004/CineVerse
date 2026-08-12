"""Matrix Factorization Recommendation Model using Singular Value Decomposition (SVD) and Biased Latent Factors."""

import numpy as np
import pandas as pd  # type: ignore
from typing import List, Dict, Any, Optional, Tuple

from src.ml.ml_utils import logger, timer_decorator, set_seed
from src.ml.preprocessing import Preprocessor


class MatrixFactorizationModel:
    """Biased Matrix Factorization (SVD) estimating user and item latent vectors."""

    def __init__(self, n_factors: int = 20, lr: float = 0.005, reg: float = 0.02, n_epochs: int = 25):
        self.n_factors = n_factors
        self.lr = lr
        self.reg = reg
        self.n_epochs = n_epochs

        self.global_mean: float = 3.5
        self.user_biases: Optional[np.ndarray] = None
        self.item_biases: Optional[np.ndarray] = None
        self.P: Optional[np.ndarray] = None  # User latent matrix (n_users x n_factors)
        self.Q: Optional[np.ndarray] = None  # Item latent matrix (n_items x n_factors)

        self.preprocessor = Preprocessor()
        self.is_fitted: bool = False

    @timer_decorator
    def fit(self, users_df: pd.DataFrame, movies_df: pd.DataFrame, ratings_df: pd.DataFrame) -> "MatrixFactorizationModel":
        """Fits user and item biases and latent factor vectors using Regularized SGD."""
        set_seed(42)
        _, _, encoded_ratings = self.preprocessor.fit_transform_ids(users_df, movies_df, ratings_df)

        n_users = len(self.preprocessor.user2idx)
        n_items = len(self.preprocessor.movie2idx)

        self.global_mean = float(encoded_ratings["rating"].mean()) if not encoded_ratings.empty else 3.5
        self.user_biases = np.zeros(n_users, dtype=np.float32)
        self.item_biases = np.zeros(n_items, dtype=np.float32)

        # Initialize latent factor matrices with small random Gaussian weights
        self.P = np.random.normal(0, 0.1, (n_users, self.n_factors)).astype(np.float32)
        self.Q = np.random.normal(0, 0.1, (n_items, self.n_factors)).astype(np.float32)

        u_indices = encoded_ratings["user_idx"].values
        i_indices = encoded_ratings["movie_idx"].values
        r_values = encoded_ratings["rating"].values

        # Perform Stochastic Gradient Descent (SGD)
        for epoch in range(self.n_epochs):
            for u, i, r in zip(u_indices, i_indices, r_values):
                pred = self.global_mean + self.user_biases[u] + self.item_biases[i] + np.dot(self.P[u], self.Q[i])
                err = r - pred

                # Update biases
                self.user_biases[u] += self.lr * (err - self.reg * self.user_biases[u])
                self.item_biases[i] += self.lr * (err - self.reg * self.item_biases[i])

                # Update latent vectors
                p_u = self.P[u].copy()
                q_i = self.Q[i].copy()

                self.P[u] += self.lr * (err * q_i - self.reg * p_u)
                self.Q[i] += self.lr * (err * p_u - self.reg * q_i)

        self.is_fitted = True
        logger.info(f"MatrixFactorizationModel (SVD) fitted: {n_users} users x {n_items} items, {self.n_factors} factors.")
        return self

    def predict_rating(self, user_id: str, movie_id: str) -> float:
        """Predicts rating score for given user and movie."""
        if not self.is_fitted or self.P is None or self.Q is None:
            return self.global_mean

        u_idx = self.preprocessor.user2idx.get(str(user_id))
        i_idx = self.preprocessor.movie2idx.get(str(movie_id))

        if u_idx is None or i_idx is None or self.P is None or self.Q is None or self.user_biases is None or self.item_biases is None:
            return self.global_mean

        pred = self.global_mean + self.user_biases[u_idx] + self.item_biases[i_idx] + np.dot(self.P[u_idx], self.Q[i_idx])
        return float(np.clip(pred, 1.0, 5.0))

    def recommend(self, user_id: str, top_n: int = 10, exclude_ids: Optional[List[str]] = None) -> List[Dict[str, Any]]:
        """Recommends top-N movies with highest predicted matrix factorization ratings."""
        if not self.is_fitted or self.P is None or self.Q is None or self.user_biases is None or self.item_biases is None:
            return []

        u_idx = self.preprocessor.user2idx.get(str(user_id))
        if u_idx is None:
            return []

        excluded = set(exclude_ids or [])

        # Compute dot product across all items for target user
        predicted_ratings = self.global_mean + self.user_biases[u_idx] + self.item_biases + np.dot(self.Q, self.P[u_idx])

        top_item_indices = np.argsort(predicted_ratings)[::-1]
        recs = []
        for i_idx in top_item_indices:
            m_id = self.preprocessor.idx2movie[i_idx]
            if m_id in excluded:
                continue
            score = float(predicted_ratings[i_idx])
            recs.append({
                "movie_id": m_id,
                "score": score,
                "reason": f"High predicted affinity match ({score:.2f}/5.0 star prediction)"
            })
            if len(recs) >= top_n:
                break

        return recs
