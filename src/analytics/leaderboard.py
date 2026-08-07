"""Leaderboard generation module for ranking top platform entities."""

from typing import List, Dict, Any, Optional

from src.models.user import User
from src.models.movie import Movie
from src.models.actor import Actor
from src.models.director import Director
from src.models.community import Community
from src.models.review import Review
from src.utilities.logger import setup_logger

logger = setup_logger(__name__)


class LeaderboardManager:
    """Generates ranked leaderboards for users, movies, actors, directors, communities, and reviewers."""

    def __init__(
        self,
        users: Optional[List[User]] = None,
        movies: Optional[List[Movie]] = None,
        actors: Optional[List[Actor]] = None,
        directors: Optional[List[Director]] = None,
        communities: Optional[List[Community]] = None,
        reviews: Optional[List[Review]] = None,
    ):
        """Initializes LeaderboardManager instance."""
        self.users = users or []
        self.movies = movies or []
        self.actors = actors or []
        self.directors = directors or []
        self.communities = communities or []
        self.reviews = reviews or []

    def get_top_users(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Ranks top users by social score and total activity."""
        sorted_users = sorted(
            self.users,
            key=lambda u: (u.social_score, len(u.watched_movies), len(u.reviews)),
            reverse=True,
        )
        return [
            {
                "rank": idx + 1,
                "user_id": u.id,
                "username": u.username,
                "full_name": u.full_name,
                "social_score": u.social_score,
                "watched_count": len(u.watched_movies),
            }
            for idx, u in enumerate(sorted_users[:limit])
        ]

    def get_top_movies(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Ranks top movies by weighted rating and vote count."""
        sorted_movies = sorted(
            self.movies,
            key=lambda m: (m.average_rating, m.vote_count),
            reverse=True,
        )
        return [
            {
                "rank": idx + 1,
                "movie_id": m.movie_id,
                "title": m.title,
                "average_rating": m.average_rating,
                "vote_count": m.vote_count,
            }
            for idx, m in enumerate(sorted_movies[:limit])
        ]

    def get_top_actors(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Ranks top actors."""
        return [
            {
                "rank": idx + 1,
                "actor_id": a.actor_id,
                "name": a.name,
                "nationality": a.nationality,
            }
            for idx, a in enumerate(self.actors[:limit])
        ]

    def get_top_directors(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Ranks top directors."""
        return [
            {
                "rank": idx + 1,
                "director_id": d.director_id,
                "name": d.name,
            }
            for idx, d in enumerate(self.directors[:limit])
        ]

    def get_top_communities(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Ranks top communities by member count."""
        sorted_comms = sorted(
            self.communities,
            key=lambda c: (c.member_count, len(c.members)),
            reverse=True,
        )
        return [
            {
                "rank": idx + 1,
                "community_id": c.community_id,
                "name": c.name,
                "member_count": c.member_count,
                "category": c.category,
            }
            for idx, c in enumerate(sorted_comms[:limit])
        ]

    def get_top_reviewers(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Ranks top users by total reviews written and likes received."""
        sorted_users = sorted(
            self.users,
            key=lambda u: (len(u.reviews), u.social_score),
            reverse=True,
        )
        return [
            {
                "rank": idx + 1,
                "username": u.username,
                "review_count": len(u.reviews),
                "social_score": u.social_score,
            }
            for idx, u in enumerate(sorted_users[:limit])
        ]

    def get_top_collectors(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Ranks top collectors by watchlist and favorite movies size."""
        sorted_users = sorted(
            self.users,
            key=lambda u: (len(u.watchlist) + len(u.favorite_movies)),
            reverse=True,
        )
        return [
            {
                "rank": idx + 1,
                "username": u.username,
                "watchlist_size": len(u.watchlist),
                "favorite_movies_size": len(u.favorite_movies),
            }
            for idx, u in enumerate(sorted_users[:limit])
        ]

    def get_top_contributors(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Ranks top overall platform contributors."""
        return self.get_top_users(limit)

    def get_all_leaderboards(self, limit: int = 10) -> Dict[str, Any]:
        """Generates all platform leaderboards."""
        return {
            "top_users": self.get_top_users(limit),
            "top_movies": self.get_top_movies(limit),
            "top_actors": self.get_top_actors(limit),
            "top_directors": self.get_top_directors(limit),
            "top_communities": self.get_top_communities(limit),
            "top_reviewers": self.get_top_reviewers(limit),
            "top_collectors": self.get_top_collectors(limit),
            "top_contributors": self.get_top_contributors(limit),
        }
