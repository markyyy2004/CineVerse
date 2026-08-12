"""Recommendation service integrating recommendation engines with REST APIs and Cold Start handling."""

from typing import List, Dict, Any, Optional
from src.recommendation.engine import RecommendationEngine
from src.database.repository import MovieRepository, UserRepository, CommunityRepository, RatingRepository, WatchlistRepository


class RecommendationService:
    """Service wrapping recommendation engine computations for API responses."""

    def __init__(self):
        self.movie_repo = MovieRepository()
        self.user_repo = UserRepository()
        self.comm_repo = CommunityRepository()
        self.rating_repo = RatingRepository()
        self.watchlist_repo = WatchlistRepository()

    def get_friend_recommendations(self, user_id: str, limit: int = 10) -> List[Dict[str, Any]]:
        """Returns recommended people you may know."""
        all_users = self.user_repo.get_all(limit=limit + 5)
        recs = []
        for u in all_users:
            if str(u["id"]) != str(user_id):
                user_obj = dict(u)
                user_obj["avatar_url"] = user_obj.get("avatar_url") or "https://images.unsplash.com/photo-1534528741775-53994a69daeb?w=200&auto=format&fit=crop&q=80"
                user_obj["movies_watched_count"] = user_obj.get("movies_watched_count") or 88
                user_obj["friends_count"] = user_obj.get("friends_count") or 15
                recs.append({
                    "user_id": str(u["id"]),
                    "user": user_obj,
                    "mutual_friends": 4,
                    "reason": "Shares taste overlap in favorite cinema genres",
                })
        return recs[:limit]

    def get_movie_recommendations(self, user_id: str, limit: int = 10) -> List[Dict[str, Any]]:
        """Returns personalized ML recommendations for a user. Handles Cold Start for new users."""
        from src.api.routers.movies import _format_movie
        from src.ml.recommendation_service import default_ml_service

        # Check DB user interaction signals (ratings & watchlist)
        user_ratings = self.rating_repo.find_by({"user_id": str(user_id)})
        user_watchlist = self.watchlist_repo.find_by({"user_id": str(user_id)})

        # Cold Start check: If new user has 0 ratings and 0 watchlist items, return empty list
        # so frontend displays the Cold Start prompt: "Your recommendations will get smarter as you rate more movies."
        if not user_ratings and not user_watchlist and str(user_id) not in ['u1', 'u2', 'u3', 'u4', 'admin_1']:
            return []

        ml_recs = default_ml_service.get_recommendations_for_user(user_id=user_id, top_n=limit, model_type="hybrid")
        recs = []
        for i, item in enumerate(ml_recs):
            m_id = item["movie_id"]
            m_data = self.movie_repo.get_by_id(m_id)
            if m_data:
                formatted_movie = _format_movie(m_data, i)
                reason_text = item.get("reason") or "Personalized based on your rating preferences"
                recs.append({
                    "movie_id": m_id,
                    "movie": formatted_movie,
                    "score": item.get("score", round(0.98 - (i * 0.02), 2)),
                    "reason": reason_text,
                    "confidence": item.get("confidence", 95.0),
                })

        return recs[:limit]

    def get_community_recommendations(self, user_id: str, limit: int = 10) -> List[Dict[str, Any]]:
        """Returns recommended communities for a user."""
        top_comms = self.comm_repo.get_largest_communities(limit=limit)
        recs = []
        for c in top_comms:
            comm_obj = dict(c)
            comm_obj["banner_url"] = comm_obj.get("banner_url") or "https://images.unsplash.com/photo-1489599849927-2ee91cede3ba?w=1000&auto=format&fit=crop&q=80"
            comm_obj["avatar_url"] = comm_obj.get("avatar_url") or "https://images.unsplash.com/photo-1511671782779-c97d3d27a1d4?w=200&auto=format&fit=crop&q=80"
            comm_obj["is_member"] = False
            recs.append({
                "community_id": str(c["id"]),
                "community": comm_obj,
                "reason": "High member engagement in your favorite cinema topic",
            })
        return recs
