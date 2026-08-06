"""Friend Recommendation Controller orchestrating candidate generation, scoring, caching, and history."""

from typing import List, Optional, Dict, Any
from src.models.user import User
from src.recommendation.people_you_may_know import PeopleYouMayKnowEngine, FriendRecommendation
from src.recommendation.scoring import ScoringWeights
from src.recommendation.recommendation_cache import RecommendationCache
from src.recommendation.recommendation_history import RecommendationHistory
from src.recommendation.recommendation_statistics import RecommendationStatistics
from src.recommendation.recommendation_utils import logger, measure_execution_time


class FriendRecommendationEngine:
    """Master controller for generating personalized People You May Know friend recommendations."""

    def __init__(
        self,
        users: Optional[List[User]] = None,
        weights: Optional[ScoringWeights] = None,
    ):
        """Initializes recommendation engine with candidate dataset and scoring weights."""
        self._users: List[User] = users or []
        self._users_by_id: Dict[str, User] = {str(u.id): u for u in self._users}

        self.pymk_engine = PeopleYouMayKnowEngine(weights)
        self.cache = RecommendationCache()
        self.history = RecommendationHistory()
        self.statistics = RecommendationStatistics(self.history)

        logger.info("FriendRecommendationEngine initialized.")

    def set_users(self, users: List[User]) -> None:
        """Updates internal user pool and invalidates cache."""
        self._users = users
        self._users_by_id = {str(u.id): u for u in self._users}
        self.cache.invalidate()
        logger.info(f"FriendRecommendationEngine: Loaded {len(users)} users into candidate pool.")

    def recommend_friends_for_user(
        self,
        user_or_id: Any,
        limit: int = 10,
        use_cache: bool = True,
    ) -> List[FriendRecommendation]:
        """Generates top friend recommendations for target user."""
        target_user: Optional[User] = None

        if isinstance(user_or_id, User):
            target_user = user_or_id
        else:
            target_user = self._users_by_id.get(str(user_or_id))

        if not target_user:
            logger.warning(f"FriendRecommendationEngine: User '{user_or_id}' not found in candidate pool.")
            return []

        user_id_str = str(target_user.id)

        # Check cache
        if use_cache:
            cached_recs = self.cache.get(user_id_str, limit)
            if cached_recs is not None:
                return cached_recs

        # Execute recommendation generation and measure latency
        recs, exec_time = measure_execution_time(
            self.pymk_engine.recommend,
            target_user=target_user,
            all_users=self._users,
            limit=limit,
        )

        # Cache & record transaction
        self.cache.set(user_id_str, limit, recs)
        self.history.record_recommendation(user_id_str, recs, exec_time)

        return recs

    def recommend_for_all_users(self, limit: int = 5) -> Dict[str, List[FriendRecommendation]]:
        """Generates recommendations for all loaded active users."""
        results = {}
        for user in self._users:
            u_id_str = str(user.id)
            results[u_id_str] = self.recommend_friends_for_user(user, limit=limit)
        return results
