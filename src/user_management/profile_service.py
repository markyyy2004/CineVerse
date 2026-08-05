"""Profile Service module encapsulating social network business logic operations."""

from typing import Any, Dict, List, Optional, Tuple, Union
from src.models.user import User
from src.user_management.profile_manager import ProfileManager
from src.user_management.profile_statistics import ProfileStatistics
from src.user_management.profile_utils import logger


class ProfileService:
    """Provides high-level social actions (friendships, watch history, communities, ratings, reviews)."""

    def __init__(self, manager: Optional[ProfileManager] = None):
        """Initializes ProfileService bound to a ProfileManager instance.

        Args:
            manager: ProfileManager instance. Defaults to a new auto-loaded ProfileManager.
        """
        self.manager = manager or ProfileManager()

    def add_friend(
        self, user_id: Union[int, str], friend_id: Union[int, str]
    ) -> Tuple[User, User]:
        """Establishes a bi-directional friendship link between two users."""
        u1 = self.manager.load_profile(user_id)
        u2 = self.manager.load_profile(friend_id)

        if u1.id == u2.id:
            raise ValueError("Users cannot add themselves as friends.")

        if u2.id not in u1.friends:
            u1.friends.append(u2.id)
        if u1.id not in u2.friends:
            u2.friends.append(u1.id)

        u1.social_score = ProfileStatistics.calculate_social_score(u1)
        u2.social_score = ProfileStatistics.calculate_social_score(u2)

        logger.info(f"ProfileService: Added friend link between @{u1.username} and @{u2.username}")
        return u1, u2

    def remove_friend(
        self, user_id: Union[int, str], friend_id: Union[int, str]
    ) -> Tuple[User, User]:
        """Removes a bi-directional friendship link between two users."""
        u1 = self.manager.load_profile(user_id)
        u2 = self.manager.load_profile(friend_id)

        if u2.id in u1.friends:
            u1.friends.remove(u2.id)
        if u1.id in u2.friends:
            u2.friends.remove(u1.id)

        u1.social_score = ProfileStatistics.calculate_social_score(u1)
        u2.social_score = ProfileStatistics.calculate_social_score(u2)

        logger.info(f"ProfileService: Removed friend link between @{u1.username} and @{u2.username}")
        return u1, u2

    def add_movie_to_watch_history(
        self, user_id: Union[int, str], movie_id: Union[int, str]
    ) -> User:
        """Adds a movie ID to user's watched_movies history and updates activity tier."""
        user = self.manager.load_profile(user_id)
        if movie_id not in user.watched_movies:
            user.watched_movies.append(movie_id)

        # Remove from watchlist if present
        if movie_id in user.watchlist:
            user.watchlist.remove(movie_id)

        user.activity_level = ProfileStatistics.calculate_activity_level(user)
        logger.info(f"ProfileService: User @{user.username} watched movie ID {movie_id}")
        return user

    def add_to_watchlist(
        self, user_id: Union[int, str], movie_id: Union[int, str]
    ) -> User:
        """Adds a movie ID to user's watchlist."""
        user = self.manager.load_profile(user_id)
        if movie_id not in user.watchlist and movie_id not in user.watched_movies:
            user.watchlist.append(movie_id)
            logger.info(f"ProfileService: Added movie ID {movie_id} to @{user.username}'s watchlist.")
        return user

    def remove_from_watchlist(
        self, user_id: Union[int, str], movie_id: Union[int, str]
    ) -> User:
        """Removes a movie ID from user's watchlist."""
        user = self.manager.load_profile(user_id)
        if movie_id in user.watchlist:
            user.watchlist.remove(movie_id)
            logger.info(f"ProfileService: Removed movie ID {movie_id} from @{user.username}'s watchlist.")
        return user

    def join_community(
        self, user_id: Union[int, str], community_id: Union[int, str]
    ) -> User:
        """Adds a community ID to user's joined_communities."""
        user = self.manager.load_profile(user_id)
        if community_id not in user.joined_communities:
            user.joined_communities.append(community_id)
            user.social_score = ProfileStatistics.calculate_social_score(user)
            logger.info(f"ProfileService: User @{user.username} joined community ID {community_id}")
        return user

    def leave_community(
        self, user_id: Union[int, str], community_id: Union[int, str]
    ) -> User:
        """Removes a community ID from user's joined_communities."""
        user = self.manager.load_profile(user_id)
        if community_id in user.joined_communities:
            user.joined_communities.remove(community_id)
            user.social_score = ProfileStatistics.calculate_social_score(user)
            logger.info(f"ProfileService: User @{user.username} left community ID {community_id}")
        return user

    def rate_movie(
        self, user_id: Union[int, str], movie_id: Union[int, str], score: float
    ) -> User:
        """Records or updates a user's movie rating (1.0 to 5.0)."""
        if not (1.0 <= float(score) <= 5.0):
            raise ValueError(f"Rating score '{score}' must be between 1.0 and 5.0.")

        user = self.manager.load_profile(user_id)
        # Update existing rating or append new rating entry
        existing = next((r for r in user.ratings if r.get("movie_id") == movie_id), None)
        if existing:
            existing["rating"] = float(score)
        else:
            user.ratings.append({"user_id": user.id, "movie_id": movie_id, "rating": float(score)})

        user.social_score = ProfileStatistics.calculate_social_score(user)
        logger.info(f"ProfileService: User @{user.username} rated movie ID {movie_id} with score {score}")
        return user

    def write_review(
        self,
        user_id: Union[int, str],
        movie_id: Union[int, str],
        review_text: str,
        rating: Optional[float] = None,
    ) -> User:
        """Records a user movie review and optional rating."""
        if not review_text or not review_text.strip():
            raise ValueError("Review text cannot be empty.")

        user = self.manager.load_profile(user_id)
        rev_entry = {
            "id": len(user.reviews) + 1,
            "user_id": user.id,
            "movie_id": movie_id,
            "review": review_text.strip(),
            "likes": 0,
        }
        user.reviews.append(rev_entry)

        if rating is not None:
            self.rate_movie(user_id, movie_id, rating)

        user.social_score = ProfileStatistics.calculate_social_score(user)
        logger.info(f"ProfileService: User @{user.username} wrote a review for movie ID {movie_id}")
        return user
