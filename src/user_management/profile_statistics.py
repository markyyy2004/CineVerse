"""Profile statistics generator for activity tier, social score, and user metrics."""

from collections import Counter
from typing import Any, Dict
from src.models.user import User


class ProfileStatistics:
    """Provides analytical counters and metrics for user profiles."""

    @staticmethod
    def calculate_activity_level(user: User) -> str:
        """Calculates activity tier based on total watched movies count.

        Tiers:
        - < 20: New User
        - 20 - 79: Casual Viewer
        - 80 - 199: Movie Buff
        - >= 200: Cinephile
        """
        count = len(user.watched_movies)
        if count < 20:
            return "New User"
        elif count < 80:
            return "Casual Viewer"
        elif count < 200:
            return "Movie Buff"
        else:
            return "Cinephile"

    @staticmethod
    def calculate_social_score(user: User) -> int:
        """Calculates social engagement score based on friends, communities, reviews, and ratings."""
        friend_pts = len(user.friends) * 2
        community_pts = len(user.joined_communities) * 3
        review_pts = len(user.reviews) * 5
        rating_pts = len(user.ratings) * 1
        return friend_pts + community_pts + review_pts + rating_pts

    @staticmethod
    def get_profile_statistics(user: User) -> Dict[str, Any]:
        """Computes comprehensive profile analytics dictionary for a User.

        Returns:
            Dict containing movies watched, watchlist size, friend count,
            community count, ratings count, reviews count, average rating,
            favorite genre, favorite actor, favorite director, activity level,
            and social score.
        """
        avg_rating = 0.0
        if user.ratings:
            scores = [
                float(r.get("rating", r.get("score", 0)))
                for r in user.ratings
                if isinstance(r, dict) and ("rating" in r or "score" in r)
            ]
            if scores:
                avg_rating = round(sum(scores) / len(scores), 2)

        fav_genre = user.favorite_genres[0] if user.favorite_genres else "None"
        fav_actor = user.favorite_actors[0] if user.favorite_actors else "None"
        fav_director = user.favorite_directors[0] if user.favorite_directors else "None"

        activity = ProfileStatistics.calculate_activity_level(user)
        social = ProfileStatistics.calculate_social_score(user)

        return {
            "user_id": user.user_id,
            "username": user.username,
            "movies_watched": len(user.watched_movies),
            "watchlist_size": len(user.watchlist),
            "friends_count": len(user.friends),
            "communities_count": len(user.joined_communities),
            "ratings_count": len(user.ratings),
            "reviews_count": len(user.reviews),
            "average_rating_given": avg_rating,
            "favorite_genre": fav_genre,
            "favorite_actor": fav_actor,
            "favorite_director": fav_director,
            "activity_level": activity,
            "social_score": social,
        }
