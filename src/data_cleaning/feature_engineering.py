"""Feature engineering module for deriving new analysis attributes."""

from typing import Any, Dict, List, Tuple
from src.data_cleaning.cleaner_utils import logger


class FeatureEngineer:
    """Computes and injects derived feature attributes into clean datasets."""

    @staticmethod
    def apply_feature_engineering(
        datasets: Dict[str, List[Dict[str, Any]]]
    ) -> Tuple[Dict[str, List[Dict[str, Any]]], int]:
        """Derives new features across Movies, Users, and Reviews.

        Args:
            datasets: Dictionary mapping dataset names to record lists.

        Returns:
            Tuple of (enriched_datasets_dict, total_features_created_count).
        """
        logger.info("FeatureEngineer: Generating derived features...")
        features_created = 0

        # 1. Movie Features
        for movie in datasets.get("movies", []):
            runtime = movie.get("runtime", movie.get("duration_minutes", 100))
            if runtime < 90:
                movie["runtime_category"] = "Short"
            elif runtime <= 150:
                movie["runtime_category"] = "Medium"
            else:
                movie["runtime_category"] = "Long"
            features_created += 1

            rating = movie.get("imdb_rating", movie.get("average_rating", 5.0))
            if rating >= 9.0:
                movie["popularity_category"] = "Legendary"
            elif rating >= 8.0:
                movie["popularity_category"] = "Excellent"
            elif rating >= 7.0:
                movie["popularity_category"] = "Good"
            elif rating >= 6.0:
                movie["popularity_category"] = "Average"
            else:
                movie["popularity_category"] = "Low Rated"
            features_created += 1

        # 2. User Features
        for user in datasets.get("users", []):
            watched_count = len(user.get("watched_movies", []))
            if watched_count < 20:
                user["activity_level"] = "New User"
            elif watched_count <= 100:
                user["activity_level"] = "Regular"
            elif watched_count <= 300:
                user["activity_level"] = "Movie Buff"
            else:
                user["activity_level"] = "Cinephile"
            features_created += 1

            friend_count = len(user.get("friends", []))
            community_count = len(user.get("joined_communities", []))
            user["social_score"] = (friend_count * 2) + community_count
            features_created += 1

        # 3. Reviewer Features (Reviewer Level based on user's total review count)
        user_review_counts: Dict[Any, int] = {}
        for rev in datasets.get("reviews", []):
            u_id = rev.get("user_id")
            if u_id is not None:
                user_review_counts[u_id] = user_review_counts.get(u_id, 0) + 1

        for rev in datasets.get("reviews", []):
            u_id = rev.get("user_id")
            total_revs = user_review_counts.get(u_id, 1) if u_id is not None else 1
            if total_revs < 5:
                rev["reviewer_level"] = "Novice"
            elif total_revs <= 20:
                rev["reviewer_level"] = "Contributor"
            else:
                rev["reviewer_level"] = "Critic"
            features_created += 1

        logger.info(
            f"FeatureEngineer: Feature engineering completed. Total derived features generated: {features_created}."
        )
        return datasets, features_created
