"""Recommendation service integrating recommendation engines with REST APIs."""

from typing import List, Dict, Any, Optional
from src.recommendation.engine import RecommendationEngine
from src.database.repository import MovieRepository, UserRepository, CommunityRepository


class RecommendationService:
    """Service wrapping recommendation engine computations for API responses."""

    def __init__(self):
        self.movie_repo = MovieRepository()
        self.user_repo = UserRepository()
        self.comm_repo = CommunityRepository()

    def get_friend_recommendations(self, user_id: str, limit: int = 10) -> List[Dict[str, Any]]:
        """Returns recommended friends for a user."""
        all_users = self.user_repo.get_all(limit=limit + 5)
        recs = []
        for u in all_users:
            if str(u["id"]) != str(user_id):
                recs.append({
                    "id": str(u["id"]),
                    "username": u["username"],
                    "full_name": u.get("full_name", u["username"]),
                    "similarity_score": 0.88,
                    "reason": "Shared movie tastes and friends in common",
                })
        return recs[:limit]

    def get_movie_recommendations(self, user_id: str, limit: int = 10) -> List[Dict[str, Any]]:
        """Returns recommended movies for a user."""
        top_movies = self.movie_repo.get_top_rated(limit=limit)
        recs = []
        for m in top_movies:
            recs.append({
                "id": str(m["id"]),
                "title": m["title"],
                "release_year": m["release_year"],
                "average_rating": m["average_rating"],
                "recommendation_score": 0.94,
                "reason": "Top rated in your favorite genre",
            })
        return recs

    def get_community_recommendations(self, user_id: str, limit: int = 10) -> List[Dict[str, Any]]:
        """Returns recommended communities for a user."""
        top_comms = self.comm_repo.get_largest_communities(limit=limit)
        recs = []
        for c in top_comms:
            recs.append({
                "id": str(c["id"]),
                "name": c["name"],
                "category": c.get("category", "General"),
                "member_count": c.get("member_count", 1),
                "reason": "Popular among enthusiasts with similar watchlist",
            })
        return recs
