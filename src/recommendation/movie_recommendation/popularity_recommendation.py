"""Popularity and Hidden Gems recommendation module."""

from typing import List, Dict, Set
from src.models.user import User
from src.models.movie import Movie


class PopularityRecommender:
    """Recommends popular top-rated catalog movies and hidden gem discoveries."""

    def __init__(self, movies: List[Movie]):
        self.movies = movies

    def recommend(self, target_user: User) -> Dict[str, float]:
        """Calculates popularity scores for unseen movies."""
        watched_set: Set[str] = {str(m) for m in target_user.watched_movies}

        scores: Dict[str, float] = {}
        for movie in self.movies:
            m_id_str = str(movie.movie_id)
            if m_id_str in watched_set:
                continue

            pop_score = (movie.average_rating * 10.0) + min(20.0, float(movie.vote_count) * 0.05)
            scores[m_id_str] = round(pop_score, 2)

        return scores

    def recommend_hidden_gems(self, target_user: User) -> Dict[str, float]:
        """Recommends hidden gems (movies with high rating >= 8.0 but fewer total votes/views)."""
        watched_set: Set[str] = {str(m) for m in target_user.watched_movies}

        scores: Dict[str, float] = {}
        for movie in self.movies:
            m_id_str = str(movie.movie_id)
            if m_id_str in watched_set:
                continue

            if movie.average_rating >= 8.0 and movie.vote_count < 1000:
                scores[m_id_str] = round(movie.average_rating * 12.0 + 20.0, 2)

        return scores
