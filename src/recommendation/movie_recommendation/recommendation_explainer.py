"""Explainable AI module generating clear human-readable reasons for movie recommendations."""

from typing import List, Dict, Any, Set
from src.models.user import User
from src.models.movie import Movie


class RecommendationExplainer:
    """Generates human-readable explanations for movie recommendations."""

    @staticmethod
    def generate_reasons(
        user: User,
        movie: Movie,
        strategy_scores: Dict[str, float],
    ) -> List[str]:
        """Produces list of explanatory text statements."""
        reasons: List[str] = []

        # Collaborative
        if strategy_scores.get("collaborative", 0.0) > 0.0:
            reasons.append("Watched by users with similar movie tastes")

        # Director
        fav_directors: Set[str] = {str(d).strip().lower() for d in user.favorite_directors}
        if str(movie.director_id).strip().lower() in fav_directors:
            reasons.append("Directed by your favorite director")

        # Actor
        fav_actors: Set[str] = {str(a).strip().lower() for a in user.favorite_actors}
        movie_actors: Set[str] = {str(a).strip().lower() for a in movie.actor_ids}
        actor_match = fav_actors.intersection(movie_actors)
        if actor_match:
            reasons.append(f"Stars your favorite actor ({list(actor_match)[0].title()})")

        # Genre
        fav_genres: Set[str] = {str(g).strip().lower() for g in user.favorite_genres}
        movie_genres: Set[str] = {str(g).strip().lower() for g in movie.genre_ids}
        genre_match = fav_genres.intersection(movie_genres)
        if genre_match:
            reasons.append(f"Matches favorite genre ({list(genre_match)[0].title()})")

        # Community
        if strategy_scores.get("community", 0.0) > 0.0:
            reasons.append("Popular in your joined communities")

        # Trending / Popularity
        if strategy_scores.get("trending", 0.0) > 15.0 or movie.release_year >= 2024:
            reasons.append("Trending on CineVerse")

        if movie.average_rating >= 8.5:
            reasons.append("Highly rated masterpiece")

        if not reasons:
            reasons.append("Recommended catalog match based on your viewing history")

        return reasons
