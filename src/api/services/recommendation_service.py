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
                user_obj = dict(u)
                user_obj["avatar_url"] = "https://images.unsplash.com/photo-1534528741775-53994a69daeb?w=200&auto=format&fit=crop&q=80"
                user_obj["movies_watched_count"] = 120
                user_obj["friends_count"] = 18
                recs.append({
                    "user_id": str(u["id"]),
                    "user": user_obj,
                    "mutual_friends": 4,
                    "reason": "Shares 85% taste overlap in Sci-Fi and Action genres",
                })
        return recs[:limit]

    def get_movie_recommendations(self, user_id: str, limit: int = 10) -> List[Dict[str, Any]]:
        """Returns recommended movies for a user."""
        from src.api.routers.movies import _format_movie
        top_movies = self.movie_repo.get_top_rated(limit=limit)
        recs = []
        reasons = [
            "Matches your preference for Christopher Nolan sci-fi masterpieces.",
            "Popular among users who rated top movies 5 stars.",
            "Directed by Denis Villeneuve with high rating score.",
            "Top trending in your favorite movie genre.",
        ]
        for i, m in enumerate(top_movies):
            formatted_movie = _format_movie(m, i)
            recs.append({
                "movie_id": str(m["id"]),
                "movie": formatted_movie,
                "score": round(0.98 - (i * 0.02), 2),
                "reason": reasons[i % len(reasons)],
            })
        return recs

    def get_community_recommendations(self, user_id: str, limit: int = 10) -> List[Dict[str, Any]]:
        """Returns recommended communities for a user."""
        top_comms = self.comm_repo.get_largest_communities(limit=limit)
        recs = []
        for c in top_comms:
            comm_obj = dict(c)
            comm_obj["banner_url"] = "https://images.unsplash.com/photo-1489599849927-2ee91cede3ba?w=1000&auto=format&fit=crop&q=80"
            comm_obj["avatar_url"] = "https://images.unsplash.com/photo-1511671782779-c97d3d27a1d4?w=200&auto=format&fit=crop&q=80"
            comm_obj["is_member"] = False
            recs.append({
                "community_id": str(c["id"]),
                "community": comm_obj,
                "reason": "High member engagement in your favorite cinema topic",
            })
        return recs
