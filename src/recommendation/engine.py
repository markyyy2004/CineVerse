"""Recommendation Engine wrapper maintaining backward compatibility across recommendation modules."""

from typing import List, Optional
from src.models.movie import Movie
from src.models.user import User
from src.models.community import Community
from src.recommendation.recommendation_engine import FriendRecommendationEngine
from src.recommendation.recommendation_utils import logger


class RecommendationEngine:
    """Engine interface for personalized collaborative, content, and graph recommendations."""

    def __init__(self, users: Optional[List[User]] = None):
        """Initializes recommendation engine instance."""
        self._friend_engine = FriendRecommendationEngine(users=users)
        logger.info("RecommendationEngine initialized.")

    def set_users(self, users: List[User]) -> None:
        """Updates internal users list in recommendation engine."""
        self._friend_engine.set_users(users)

    def recommend_movies_for_user(self, user_id: str, limit: int = 10) -> List[Movie]:
        """Recommends personalized movies for a target user based on taste profile."""
        logger.info(f"recommend_movies_for_user called for user '{user_id}' with limit {limit} (Placeholder for Phase 8).")
        return []

    def recommend_friends_for_user(self, user_id: str, limit: int = 5) -> List[User]:
        """Recommends potential friends for a target user ('People You May Know')."""
        recs = self._friend_engine.recommend_friends_for_user(user_id, limit=limit)
        return [r.candidate for r in recs]

    def recommend_communities_for_user(self, user_id: str, limit: int = 5) -> List[Community]:
        """Recommends communities for a target user based on movie interests and friend membership."""
        logger.info(f"recommend_communities_for_user called for user '{user_id}' with limit {limit} (Placeholder for Phase 9).")
        return []
