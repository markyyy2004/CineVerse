"""Duplicate removal module for CineVerse Data Cleaning Engine.

Handles record-level primary key deduplication and internal attribute deduplication.
"""

from typing import Any, Dict, List, Set, Tuple
from src.data_cleaning.cleaner_utils import dedupe_list, logger


class DuplicateCleaner:
    """Provides methods to clean entity record duplicates and attribute duplicates."""

    @staticmethod
    def clean_entity_duplicates(
        records: List[Dict[str, Any]], id_field: str = "id", entity_name: str = "Entity"
    ) -> Tuple[List[Dict[str, Any]], int]:
        """Removes duplicate entity records by primary key.

        Args:
            records: List of record dictionaries.
            id_field: Primary key name.
            entity_name: Name of entity for logging.

        Returns:
            Tuple of (cleaned_records, duplicates_removed_count).
        """
        seen_ids: Set[Any] = set()
        cleaned: List[Dict[str, Any]] = []
        dupes_count = 0

        for rec in records:
            rec_id = rec.get(id_field)
            if rec_id is None or rec_id in seen_ids:
                dupes_count += 1
            else:
                seen_ids.add(rec_id)
                cleaned.append(rec)

        if dupes_count > 0:
            logger.info(f"DuplicateCleaner: Removed {dupes_count} duplicate {entity_name} records.")
        return cleaned, dupes_count

    @staticmethod
    def clean_pair_duplicates(
        records: List[Dict[str, Any]], key_fields: Tuple[str, str], entity_name: str = "PairEntity"
    ) -> Tuple[List[Dict[str, Any]], int]:
        """Deduplicates pair records (e.g. user_id & movie_id, or user_id & friend_id).

        Args:
            records: List of record dictionaries.
            key_fields: Tuple of 2 field names making up the compound key.
            entity_name: Entity label for logging.

        Returns:
            Tuple of (cleaned_records, duplicates_removed_count).
        """
        seen_pairs: Set[Tuple[Any, Any]] = set()
        cleaned: List[Dict[str, Any]] = []
        dupes_count = 0
        k1, k2 = key_fields

        for rec in records:
            v1, v2 = rec.get(k1), rec.get(k2)
            if v1 is None or v2 is None:
                dupes_count += 1
                continue

            pair = (v1, v2)
            if pair in seen_pairs:
                dupes_count += 1
            else:
                seen_pairs.add(pair)
                cleaned.append(rec)

        if dupes_count > 0:
            logger.info(f"DuplicateCleaner: Removed {dupes_count} duplicate {entity_name} pair entries.")
        return cleaned, dupes_count

    @staticmethod
    def clean_user_internal_duplicates(
        users: List[Dict[str, Any]]
    ) -> Tuple[List[Dict[str, Any]], int]:
        """Deduplicates internal list attributes within User records.

        Lists deduplicated: friends, watched_movies, watchlist, favorite_genres,
        favorite_actors, favorite_directors, joined_communities.
        """
        total_internal_dupes = 0
        list_fields = [
            "friends",
            "watched_movies",
            "watchlist",
            "favorite_genres",
            "favorite_actors",
            "favorite_directors",
            "joined_communities",
        ]

        for u in users:
            for field in list_fields:
                if field in u and isinstance(u[field], list):
                    original_len = len(u[field])
                    deduped = dedupe_list(u[field])
                    u[field] = deduped
                    total_internal_dupes += original_len - len(deduped)

        if total_internal_dupes > 0:
            logger.info(f"DuplicateCleaner: Deduplicated {total_internal_dupes} user internal list items.")
        return users, total_internal_dupes

    @staticmethod
    def clean_movie_internal_duplicates(
        movies: List[Dict[str, Any]]
    ) -> Tuple[List[Dict[str, Any]], int]:
        """Deduplicates internal list attributes within Movie records.

        Lists deduplicated: actor_ids, genre_ids, streaming_platforms, award_ids.
        """
        total_internal_dupes = 0
        list_fields = ["actor_ids", "genre_ids", "streaming_platforms", "award_ids"]

        for m in movies:
            for field in list_fields:
                if field in m and isinstance(m[field], list):
                    original_len = len(m[field])
                    deduped = dedupe_list(m[field])
                    m[field] = deduped
                    total_internal_dupes += original_len - len(deduped)

        if total_internal_dupes > 0:
            logger.info(f"DuplicateCleaner: Deduplicated {total_internal_dupes} movie internal list items.")
        return movies, total_internal_dupes
