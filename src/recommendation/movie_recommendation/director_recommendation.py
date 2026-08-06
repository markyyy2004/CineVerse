"""Director-based movie recommendation module."""

from typing import List, Dict, Set
from src.models.user import User
from src.models.movie import Movie


class DirectorRecommender:
    """Recommends unseen movies directed by user's favorite directors."""

    def __init__(self, movies: List[Movie]):
        self.movies = movies

    def recommend(self, target_user: User) -> Dict[str, float]:
        watched_set: Set[str] = {str(m) for m in target_user.watched_movies}
        fav_directors: Set[str] = {str(d).strip().lower() for d in target_user.favorite_directors}

        scores: Dict[str, float] = {}
        if not fav_directors:
            return scores

        for movie in self.movies:
            m_id_str = str(movie.movie_id)
            if m_id_str in watched_set:
                continue

            director_str = str(movie.director_id).strip().lower()
            if director_str in fav_directors:
                scores[m_id_str] = 40.0 + (movie.average_rating * 5.0)

        return scores
