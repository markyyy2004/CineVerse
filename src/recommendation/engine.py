"""Recommendation Engine wrapper maintaining backward compatibility across recommendation modules."""

from typing import List, Optional
from src.models.movie import Movie
from src.models.user import User
from src.models.community import Community
from src.recommendation.recommendation_engine import FriendRecommendationEngine
from src.recommendation.movie_recommendation.movie_recommendation_engine import MovieRecommendationEngine
from src.community.community_engine import CommunityEngine
from src.recommendation.recommendation_utils import logger


class RecommendationEngine:
    """Engine interface for personalized collaborative, content, and graph recommendations."""

    def __init__(
        self,
        users: Optional[List[User]] = None,
        movies: Optional[List[Movie]] = None,
        communities: Optional[List[Community]] = None,
    ):
        """Initializes recommendation engine instance."""
        self._friend_engine = FriendRecommendationEngine(users=users)
        self._movie_engine = MovieRecommendationEngine(users=users, movies=movies)
        self._community_engine = CommunityEngine(communities=communities)
        logger.info("RecommendationEngine initialized.")

    def set_users(self, users: List[User]) -> None:
        """Updates internal users list in recommendation engine."""
        self._friend_engine.set_users(users)
        self._movie_engine.set_catalog(users=users, movies=self._movie_engine._movies)

    def set_catalog(
        self,
        users: List[User],
        movies: List[Movie],
        communities: Optional[List[Community]] = None,
    ) -> None:
        """Updates users, movies, and communities catalog in recommendation engine."""
        self._friend_engine.set_users(users)
        self._movie_engine.set_catalog(users=users, movies=movies)
        if communities:
            self._community_engine.set_communities(communities)

    def recommend_movies_for_user(self, user_id: str, limit: int = 10) -> List[Movie]:
        """Recommends personalized movies for a target user based on taste profile."""
        recs = self._movie_engine.recommend_movies_for_user(user_id, limit=limit)
        return [r.movie for r in recs]

    def recommend_friends_for_user(self, user_id: str, limit: int = 5) -> List[User]:
        """Recommends potential friends for a target user ('People You May Know')."""
        recs = self._friend_engine.recommend_friends_for_user(user_id, limit=limit)
        return [r.candidate for r in recs]

    def recommend_communities_for_user(self, user_id: str, limit: int = 5) -> List[Community]:
        """Recommends communities for a target user based on movie interests and friend membership."""
        user = self._friend_engine._users_by_id.get(str(user_id))
        if not user:
            logger.warning(f"RecommendationEngine: Target user '{user_id}' not found for community recs.")
            return []
        recs = self._community_engine.recommend_communities_for_user(user, limit=limit)
        return [r.community for r in recs]
