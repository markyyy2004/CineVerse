"""Relationship validation module for CineVerse Data Cleaning Engine.

Verifies foreign-key integrity across interconnected datasets and purges broken references.
"""

from typing import Any, Dict, List, Set, Tuple
from src.data_cleaning.cleaner_utils import logger


class RelationshipValidator:
    """Provides methods to validate foreign key relationships across datasets."""

    @staticmethod
    def validate_relationships(
        datasets: Dict[str, List[Dict[str, Any]]]
    ) -> Tuple[Dict[str, List[Dict[str, Any]]], int]:
        """Validates all entity foreign-key relationships and removes broken references.

        Args:
            datasets: Dictionary mapping dataset keys to record lists.

        Returns:
            Tuple of (cleaned_datasets_dict, total_broken_references_removed).
        """
        logger.info("RelationshipValidator: Extracting primary key ID sets...")

        user_ids: Set[int] = {u["id"] for u in datasets.get("users", []) if "id" in u}
        movie_ids: Set[int] = {m["id"] for m in datasets.get("movies", []) if "id" in m}
        actor_ids: Set[int] = {a["id"] for a in datasets.get("actors", []) if "id" in a}
        director_ids: Set[int] = {d["id"] for d in datasets.get("directors", []) if "id" in d}
        genre_ids: Set[int] = {g["id"] for g in datasets.get("genres", []) if "id" in g}
        community_ids: Set[int] = {c["id"] for c in datasets.get("communities", []) if "id" in c}

        broken_refs_removed = 0

        # 1. Clean Users foreign key lists
        for user in datasets.get("users", []):
            # Friends
            if "friends" in user:
                orig = len(user["friends"])
                user["friends"] = [fid for fid in user["friends"] if fid in user_ids and fid != user["id"]]
                broken_refs_removed += orig - len(user["friends"])

            # Watched movies
            if "watched_movies" in user:
                orig = len(user["watched_movies"])
                user["watched_movies"] = [mid for mid in user["watched_movies"] if mid in movie_ids]
                broken_refs_removed += orig - len(user["watched_movies"])

            # Watchlist
            if "watchlist" in user:
                orig = len(user["watchlist"])
                user["watchlist"] = [mid for mid in user["watchlist"] if mid in movie_ids]
                broken_refs_removed += orig - len(user["watchlist"])

            # Favorite genres
            if "favorite_genres" in user:
                orig = len(user["favorite_genres"])
                user["favorite_genres"] = [gid for gid in user["favorite_genres"] if gid in genre_ids]
                broken_refs_removed += orig - len(user["favorite_genres"])

            # Favorite actors
            if "favorite_actors" in user:
                orig = len(user["favorite_actors"])
                user["favorite_actors"] = [aid for aid in user["favorite_actors"] if aid in actor_ids]
                broken_refs_removed += orig - len(user["favorite_actors"])

            # Favorite directors
            if "favorite_directors" in user:
                orig = len(user["favorite_directors"])
                user["favorite_directors"] = [did for did in user["favorite_directors"] if did in director_ids]
                broken_refs_removed += orig - len(user["favorite_directors"])

            # Joined communities
            if "joined_communities" in user:
                orig = len(user["joined_communities"])
                user["joined_communities"] = [cid for cid in user["joined_communities"] if cid in community_ids]
                broken_refs_removed += orig - len(user["joined_communities"])

        # 2. Clean Movies foreign keys
        for movie in datasets.get("movies", []):
            if "director_id" in movie and movie["director_id"] not in director_ids:
                if director_ids:
                    movie["director_id"] = next(iter(director_ids))
                    broken_refs_removed += 1

            if "actor_ids" in movie:
                orig = len(movie["actor_ids"])
                movie["actor_ids"] = [aid for aid in movie["actor_ids"] if aid in actor_ids]
                broken_refs_removed += orig - len(movie["actor_ids"])

            if "genre_ids" in movie:
                orig = len(movie["genre_ids"])
                movie["genre_ids"] = [gid for gid in movie["genre_ids"] if gid in genre_ids]
                broken_refs_removed += orig - len(movie["genre_ids"])

        # 3. Clean Actors & Directors movie_ids back-references
        for actor in datasets.get("actors", []):
            if "movie_ids" in actor:
                orig = len(actor["movie_ids"])
                actor["movie_ids"] = [mid for mid in actor["movie_ids"] if mid in movie_ids]
                broken_refs_removed += orig - len(actor["movie_ids"])

        for director in datasets.get("directors", []):
            if "movie_ids" in director:
                orig = len(director["movie_ids"])
                director["movie_ids"] = [mid for mid in director["movie_ids"] if mid in movie_ids]
                broken_refs_removed += orig - len(director["movie_ids"])

        # 4. Clean Ratings (must have valid user_id and movie_id)
        if "ratings" in datasets:
            orig_len = len(datasets["ratings"])
            datasets["ratings"] = [
                r for r in datasets["ratings"]
                if r.get("user_id") in user_ids and r.get("movie_id") in movie_ids
            ]
            broken_refs_removed += orig_len - len(datasets["ratings"])

        # 5. Clean Reviews (must have valid user_id and movie_id)
        if "reviews" in datasets:
            orig_len = len(datasets["reviews"])
            datasets["reviews"] = [
                rev for rev in datasets["reviews"]
                if rev.get("user_id") in user_ids and rev.get("movie_id") in movie_ids
            ]
            broken_refs_removed += orig_len - len(datasets["reviews"])

        # 6. Clean Friendships (must have valid user_id and friend_id)
        if "friendships" in datasets:
            orig_len = len(datasets["friendships"])
            datasets["friendships"] = [
                f for f in datasets["friendships"]
                if f.get("user_id") in user_ids and f.get("friend_id") in user_ids
            ]
            broken_refs_removed += orig_len - len(datasets["friendships"])

        # 7. Clean Watchlists
        if "watchlists" in datasets:
            orig_len = len(datasets["watchlists"])
            datasets["watchlists"] = [
                w for w in datasets["watchlists"]
                if w.get("user_id") in user_ids and w.get("movie_id") in movie_ids
            ]
            broken_refs_removed += orig_len - len(datasets["watchlists"])

        logger.info(
            f"RelationshipValidator: Relationship validation complete. Total broken references removed: {broken_refs_removed}."
        )
        return datasets, broken_refs_removed
