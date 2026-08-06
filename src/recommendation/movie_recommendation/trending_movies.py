"""Trending movies recommendation module based on velocity, ratings, and vote count."""

from typing import List, Dict, Set
from src.models.user import User
from src.models.movie import Movie


class TrendingMoviesRecommender:
    """Recommends trending movies based on high rating and vote counts."""

    def __init__(self, movies: List[Movie]):
        self.movies = movies

    def recommend(self, target_user: User) -> Dict[str, float]:
        watched_set: Set[str] = {str(m) for m in target_user.watched_movies}

        scores: Dict[str, float] = {}
        for movie in self.movies:
            m_id_str = str(movie.movie_id)
            if m_id_str in watched_set:
                continue

            # Velocity / Trending score formula based on rating & recency
            recency_bonus = 15.0 if movie.release_year >= 2020 else 5.0
            rating_score = movie.average_rating * 8.0
            vote_score = min(20.0, float(movie.vote_count) * 0.1)

            scores[m_id_str] = round(recency_bonus + rating_score + vote_score, 2)

        return scores
