"""Content-Based Filtering Recommendation Model using TF-IDF and Cosine Similarity."""

import numpy as np
import pandas as pd  # type: ignore
from typing import List, Dict, Any, Optional

from src.ml.ml_utils import logger, timer_decorator, safe_cosine_similarity, compute_tfidf_matrix
from src.ml.preprocessing import Preprocessor


class ContentBasedModel:
    """Computes TF-IDF item representations and user profile preferences to score content similarity."""

    def __init__(self, max_features: int = 5000):
        self.max_features = max_features
        self.tfidf_matrix: Optional[np.ndarray] = None
        self.movie_ids: List[str] = []
        self.movie2idx: Dict[str, int] = {}
        self.user_profiles: Dict[str, np.ndarray] = {}
        self.is_fitted: bool = False

    @timer_decorator
    def fit(self, movies_df: pd.DataFrame, ratings_df: pd.DataFrame) -> "ContentBasedModel":
        """Fits TF-IDF vectorizer over movie metadata and constructs user preference profiles."""
        preprocessor = Preprocessor()
        movie_ids, corpus = preprocessor.create_content_text_corpus(movies_df)

        self.movie_ids = movie_ids
        self.movie2idx = {m: i for i, m in enumerate(movie_ids)}
        sparse_tfidf = compute_tfidf_matrix(corpus, max_features=self.max_features)
        self.tfidf_matrix = sparse_tfidf.toarray() if hasattr(sparse_tfidf, "toarray") else np.asarray(sparse_tfidf)

        # Build user profile vectors from highly-rated movies
        if not ratings_df.empty:
            positive_ratings = ratings_df[ratings_df["rating"] >= 3.5].copy()
            positive_ratings["movie_id_str"] = positive_ratings["movie_id"].astype(str)
            for user_id, group in positive_ratings.groupby("user_id"):
                user_movie_indices = [self.movie2idx[m] for m in group["movie_id_str"] if m in self.movie2idx]
                if user_movie_indices:
                    # Weighted average of user's liked movie TF-IDF vectors
                    weights = group.loc[group["movie_id_str"].isin(self.movie2idx), "rating"].values.reshape(-1, 1)
                    user_vec = np.sum(self.tfidf_matrix[user_movie_indices] * weights, axis=0)
                    norm = np.linalg.norm(user_vec)
                    self.user_profiles[str(user_id)] = user_vec / (norm + 1e-8)

        self.is_fitted = True
        logger.info(f"ContentBasedModel fitted over {len(self.movie_ids)} movies and {len(self.user_profiles)} user profiles.")
        return self

    def recommend(
        self, user_id: str, top_n: int = 10, exclude_ids: Optional[List[str]] = None, user_liked_movie_ids: Optional[List[str]] = None
    ) -> List[Dict[str, Any]]:
        """Generates content-based movie recommendations for user or seed movies."""
        if not self.is_fitted or self.tfidf_matrix is None:
            raise ValueError("ContentBasedModel must be fitted before generating recommendations.")

        excluded = set(exclude_ids or [])
        user_vec = self.user_profiles.get(str(user_id))

        if user_vec is None and user_liked_movie_ids:
            indices = [self.movie2idx[m] for m in user_liked_movie_ids if m in self.movie2idx]
            if indices:
                user_vec = np.mean(self.tfidf_matrix[indices], axis=0)

        if user_vec is None:
            user_vec = np.mean(self.tfidf_matrix, axis=0)

        sim_scores = safe_cosine_similarity(user_vec.reshape(1, -1), self.tfidf_matrix).flatten()

        ranked_indices = np.argsort(sim_scores)[::-1]
        recs = []
        for idx in ranked_indices:
            m_id = self.movie_ids[idx]
            if m_id in excluded:
                continue
            recs.append({
                "movie_id": m_id,
                "score": float(sim_scores[idx]),
                "reason": "Matches your favorite genres, directors, and actors"
            })
            if len(recs) >= top_n:
                break

        return recs
