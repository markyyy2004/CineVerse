"""Collaborative Filtering recommendation module using user neighborhood similarity."""

from typing import List, Dict, Set, Any
from src.models.user import User
from src.models.movie import Movie
from src.recommendation.movie_recommendation.watch_history_similarity import WatchHistorySimilarityCalculator


class CollaborativeFilteringRecommender:
    """User-based Collaborative Filtering Recommender based on watch history overlap."""

    def __init__(self, users: List[User], movies: List[Movie]):
        """Initializes recommender with users and movies catalog."""
        self.users = users
        self.movies_by_id: Dict[str, Movie] = {str(m.movie_id): m for m in movies}

    def recommend(self, target_user: User, top_k_neighbors: int = 20) -> Dict[str, float]:
        """Calculates collaborative scores for unseen movies watched by similar users.

        Returns:
            Dict[str, float]: Mapping of movie_id -> collaborative recommendation score.
        """
        watched_set: Set[str] = {str(m) for m in target_user.watched_movies}
        target_id_str = str(target_user.id)

        # 1. Compute similarity with all other users
        neighbor_sims = []
        for u in self.users:
            if str(u.id) == target_id_str:
                continue
            sim = WatchHistorySimilarityCalculator.calculate_jaccard_similarity(target_user, u)
            if sim > 0.0:
                neighbor_sims.append((u, sim))

        # Sort neighbors by similarity descending
        neighbor_sims.sort(key=lambda x: x[1], reverse=True)
        top_neighbors = neighbor_sims[:top_k_neighbors]

        if not top_neighbors:
            return {}

        # 2. Aggregate scores for unseen movies watched by neighbors
        candidate_scores: Dict[str, float] = {}
        for neighbor, sim_score in top_neighbors:
            for m_id in neighbor.watched_movies:
                m_str = str(m_id)
                if m_str in watched_set:
                    continue
                if m_str not in self.movies_by_id:
                    continue
                candidate_scores[m_str] = candidate_scores.get(m_str, 0.0) + sim_score * 100.0

        return candidate_scores
