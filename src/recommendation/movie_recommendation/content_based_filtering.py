"""Content-based filtering recommendation module comparing movie attributes to user taste profile."""

from typing import List, Dict, Set
from src.models.user import User
from src.models.movie import Movie


class ContentBasedFilteringRecommender:
    """Content-based Recommender matching movie attributes against user profile preferences."""

    def __init__(self, movies: List[Movie]):
        """Initializes with movie catalog."""
        self.movies = movies

    def recommend(self, target_user: User) -> Dict[str, float]:
        """Calculates content similarity scores for unseen movies.

        Returns:
            Dict[str, float]: Mapping of movie_id -> content score.
        """
        watched_set: Set[str] = {str(m) for m in target_user.watched_movies}

        fav_genres: Set[str] = {str(g).strip().lower() for g in target_user.favorite_genres}
        fav_actors: Set[str] = {str(a).strip().lower() for a in target_user.favorite_actors}
        fav_directors: Set[str] = {str(d).strip().lower() for d in target_user.favorite_directors}
        user_country: str = str(target_user.country).strip().lower()
        user_language: str = str(target_user.language).strip().lower()

        scores: Dict[str, float] = {}

        for movie in self.movies:
            m_id_str = str(movie.movie_id)
            if m_id_str in watched_set:
                continue

            movie_genres: Set[str] = {str(g).strip().lower() for g in movie.genre_ids}
            movie_actors: Set[str] = {str(a).strip().lower() for a in movie.actor_ids}
            director_str: str = str(movie.director_id).strip().lower()

            match_score = 0.0

            # Genre overlap
            genre_overlap = len(fav_genres.intersection(movie_genres))
            match_score += genre_overlap * 15.0

            # Actor overlap
            actor_overlap = len(fav_actors.intersection(movie_actors))
            match_score += actor_overlap * 20.0

            # Director overlap
            if director_str in fav_directors:
                match_score += 25.0

            # Country & Language match
            if user_country and str(movie.country_id).strip().lower() == user_country:
                match_score += 5.0
            if user_language and str(movie.language_id).strip().lower() == user_language:
                match_score += 5.0

            if match_score > 0.0:
                scores[m_id_str] = match_score

        return scores
