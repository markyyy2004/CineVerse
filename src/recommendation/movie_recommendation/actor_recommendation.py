"""Actor-based movie recommendation module."""

from typing import List, Dict, Set
from src.models.user import User
from src.models.movie import Movie


class ActorRecommender:
    """Recommends unseen movies starring user's favorite actors."""

    def __init__(self, movies: List[Movie]):
        self.movies = movies

    def recommend(self, target_user: User) -> Dict[str, float]:
        watched_set: Set[str] = {str(m) for m in target_user.watched_movies}
        fav_actors: Set[str] = {str(a).strip().lower() for a in target_user.favorite_actors}

        scores: Dict[str, float] = {}
        if not fav_actors:
            return scores

        for movie in self.movies:
            m_id_str = str(movie.movie_id)
            if m_id_str in watched_set:
                continue

            movie_actors: Set[str] = {str(a).strip().lower() for a in movie.actor_ids}
            overlap = len(fav_actors.intersection(movie_actors))
            if overlap > 0:
                scores[m_id_str] = overlap * 30.0 + (movie.average_rating * 4.0)

        return scores
