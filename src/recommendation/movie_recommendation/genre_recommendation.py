"""Genre-based movie recommendation module."""

from typing import List, Dict, Set
from src.models.user import User
from src.models.movie import Movie


class GenreRecommender:
    """Recommends unseen movies matching user's favorite genres."""

    def __init__(self, movies: List[Movie]):
        self.movies = movies

    def recommend(self, target_user: User) -> Dict[str, float]:
        watched_set: Set[str] = {str(m) for m in target_user.watched_movies}
        fav_genres: Set[str] = {str(g).strip().lower() for g in target_user.favorite_genres}

        scores: Dict[str, float] = {}
        if not fav_genres:
            return scores

        for movie in self.movies:
            m_id_str = str(movie.movie_id)
            if m_id_str in watched_set:
                continue

            movie_genres: Set[str] = {str(g).strip().lower() for g in movie.genre_ids}
            overlap = len(fav_genres.intersection(movie_genres))
            if overlap > 0:
                scores[m_id_str] = overlap * 25.0 + (movie.average_rating * 5.0)

        return scores
