"""Master Movie Recommendation Engine orchestrating hybrid recommenders, cache, and history."""

from dataclasses import dataclass, field
from typing import List, Dict, Any, Optional
from src.models.user import User
from src.models.movie import Movie

from src.recommendation.movie_recommendation.hybrid_recommendation import HybridRecommender
from src.recommendation.movie_recommendation.recommendation_scoring import HybridStrategyWeights
from src.recommendation.movie_recommendation.recommendation_cache import MovieRecommendationCache
from src.recommendation.movie_recommendation.recommendation_history import MovieRecommendationHistory
from src.recommendation.movie_recommendation.recommendation_statistics import MovieRecommendationStatistics
from src.recommendation.movie_recommendation.recommendation_utils import logger, measure_execution_time


@dataclass
class MovieRecommendation:
    """Represents an explainable movie recommendation result."""

    movie: Movie
    score: float
    reasons: List[str] = field(default_factory=list)
    strategy_scores: Dict[str, float] = field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        """Converts movie recommendation to dictionary representation."""
        return {
            "movie_id": str(self.movie.movie_id),
            "title": self.movie.title,
            "release_year": self.movie.release_year,
            "average_rating": self.movie.average_rating,
            "score": self.score,
            "reasons": self.reasons,
            "strategy_scores": self.strategy_scores,
        }


class MovieRecommendationEngine:
    """Master controller generating hybrid personalized movie recommendations."""

    def __init__(
        self,
        users: Optional[List[User]] = None,
        movies: Optional[List[Movie]] = None,
        weights: Optional[HybridStrategyWeights] = None,
    ):
        self._users: List[User] = users or []
        self._movies: List[Movie] = movies or []
        self._users_by_id: Dict[str, User] = {str(u.id): u for u in self._users}

        self.hybrid_recommender = HybridRecommender(self._users, self._movies, weights)
        self.cache = MovieRecommendationCache()
        self.history = MovieRecommendationHistory()
        self.statistics = MovieRecommendationStatistics(self.history)

        logger.info("MovieRecommendationEngine initialized.")

    def set_catalog(self, users: List[User], movies: List[Movie]) -> None:
        """Updates internal dataset references and invalidates cache."""
        self._users = users
        self._movies = movies
        self._users_by_id = {str(u.id): u for u in self._users}

        self.hybrid_recommender = HybridRecommender(self._users, self._movies)
        self.cache.invalidate()
        logger.info(f"MovieRecommendationEngine: Loaded {len(users)} users and {len(movies)} movies.")

    def recommend_movies_for_user(
        self,
        user_or_id: Any,
        limit: int = 20,
        use_cache: bool = True,
    ) -> List[MovieRecommendation]:
        """Generates top N movie recommendations for a user."""
        target_user: Optional[User] = None
        if isinstance(user_or_id, User):
            target_user = user_or_id
        else:
            target_user = self._users_by_id.get(str(user_or_id))

        if not target_user:
            logger.warning(f"MovieRecommendationEngine: Target user '{user_or_id}' not found.")
            return []

        user_id_str = str(target_user.id)

        # Check cache
        if use_cache:
            cached_recs = self.cache.get(user_id_str, limit)
            if cached_recs is not None:
                return cached_recs

        # Execute hybrid recommendation pipeline and measure latency
        raw_recs, exec_time = measure_execution_time(
            self.hybrid_recommender.recommend,
            target_user=target_user,
            limit=limit,
        )

        formatted_recs = [
            MovieRecommendation(
                movie=movie,
                score=score,
                reasons=reasons,
                strategy_scores=strat_scores,
            )
            for movie, score, strat_scores, reasons in raw_recs
        ]

        # Cache & record transaction
        self.cache.set(user_id_str, limit, formatted_recs)
        self.history.record_recommendation(user_id_str, formatted_recs, exec_time)

        return formatted_recs
