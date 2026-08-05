"""Master Orchestrator Pipeline for the CineVerse Data Cleaning Engine.

Flow:
Raw Datasets -> Load -> Normalization -> Missing Values -> Deduplication -> Relationships -> Features -> Save -> Report
"""

import time
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from config.settings import settings
from src.data_loader.file_loader import FileLoader
from src.data_loader.loader import DataLoader
from src.data_cleaning.cleaner_utils import deep_copy_dataset, logger
from src.data_cleaning.duplicate_cleaner import DuplicateCleaner
from src.data_cleaning.feature_engineering import FeatureEngineer
from src.data_cleaning.missing_value_handler import MissingValueHandler
from src.data_cleaning.normalizer import Normalizer
from src.data_cleaning.relationship_validator import RelationshipValidator
from src.data_cleaning.report_generator import ReportGenerator
from src.data_cleaning.statistics import CleaningStatistics


class CleaningPipeline:
    """Master controller orchestrating the data cleaning, preprocessing, and reporting pipeline."""

    def __init__(
        self,
        raw_dir: Optional[Path] = None,
        cleaned_dir: Optional[Path] = None,
        reports_dir: Optional[Path] = None,
    ):
        """Initializes CleaningPipeline with source and destination directories.

        Args:
            raw_dir: Input raw data directory. Defaults to settings.RAW_DATA_DIR.
            cleaned_dir: Output clean data directory. Defaults to settings.CLEANED_DATA_DIR.
            reports_dir: Target report directory. Defaults to BASE_DIR / 'reports'.
        """
        self.raw_dir = raw_dir or settings.RAW_DATA_DIR
        self.cleaned_dir = cleaned_dir or settings.CLEANED_DATA_DIR
        self.reports_dir = reports_dir or (settings.BASE_DIR / "reports")
        self.loader = DataLoader(data_dir=self.raw_dir, use_cache=False)
        logger.info(
            f"CleaningPipeline initialized. Raw: {self.raw_dir}, Cleaned: {self.cleaned_dir}"
        )

    def run_pipeline(
        self, generate_reports: bool = True
    ) -> Tuple[Dict[str, List[Dict[str, Any]]], CleaningStatistics]:
        """Executes the complete data cleaning and preprocessing pipeline.

        Returns:
            Tuple of (cleaned_datasets_dict, cleaning_statistics_instance).
        """
        start_time = time.time()
        logger.info("=" * 60)
        logger.info("Starting CineVerse Data Cleaning Engine Pipeline")
        logger.info("=" * 60)

        stats = CleaningStatistics()

        # Step 1: Ingest raw datasets
        datasets = self.loader.load_all(validate=False, ignore_missing=True)
        for name, records in datasets.items():
            stats.records_loaded[name] = len(records)

        # Work on deep copies
        data_work: Dict[str, List[Dict[str, Any]]] = {
            name: deep_copy_dataset(recs) for name, recs in datasets.items()
        }

        # Step 2: Text Normalization
        data_work, norm_cnt = Normalizer.normalize_datasets(data_work)
        stats.normalizations_applied += norm_cnt

        # Step 3: Missing Value Handling
        # Users
        users, u_fixed, u_dropped = MissingValueHandler.handle_users(data_work.get("users", []))
        data_work["users"] = users
        stats.missing_values_fixed += u_fixed
        stats.records_dropped += u_dropped

        # Movies
        movies, m_fixed, m_dropped = MissingValueHandler.handle_movies(data_work.get("movies", []))
        data_work["movies"] = movies
        stats.missing_values_fixed += m_fixed
        stats.records_dropped += m_dropped

        # Actors & Directors
        actors, a_fixed, a_dropped = MissingValueHandler.handle_persons(
            data_work.get("actors", []), "Actor"
        )
        data_work["actors"] = actors
        stats.missing_values_fixed += a_fixed
        stats.records_dropped += a_dropped

        directors, d_fixed, d_dropped = MissingValueHandler.handle_persons(
            data_work.get("directors", []), "Director"
        )
        data_work["directors"] = directors
        stats.missing_values_fixed += d_fixed
        stats.records_dropped += d_dropped

        # Communities
        communities, c_fixed, c_dropped = MissingValueHandler.handle_communities(
            data_work.get("communities", [])
        )
        data_work["communities"] = communities
        stats.missing_values_fixed += c_fixed
        stats.records_dropped += c_dropped

        # Reviews
        reviews, r_fixed, r_dropped = MissingValueHandler.handle_reviews(
            data_work.get("reviews", [])
        )
        data_work["reviews"] = reviews
        stats.missing_values_fixed += r_fixed
        stats.records_dropped += r_dropped

        # Step 4: Duplicate Removal
        # Primary Key Entity Deduplication
        entity_pk_map = {
            "users": "id",
            "movies": "id",
            "actors": "id",
            "directors": "id",
            "genres": "id",
            "communities": "id",
            "reviews": "id",
            "countries": "id",
            "languages": "id",
            "studios": "id",
            "streaming_platforms": "id",
            "awards": "id",
        }
        for entity_key, pk_field in entity_pk_map.items():
            if entity_key in data_work:
                cleaned_recs, dupes = DuplicateCleaner.clean_entity_duplicates(
                    data_work[entity_key], pk_field, entity_key
                )
                data_work[entity_key] = cleaned_recs
                stats.duplicates_removed += dupes

        # Compound key deduplication
        if "ratings" in data_work:
            clean_ratings, r_dupes = DuplicateCleaner.clean_pair_duplicates(
                data_work["ratings"], ("user_id", "movie_id"), "Rating"
            )
            data_work["ratings"] = clean_ratings
            stats.duplicates_removed += r_dupes

        if "friendships" in data_work:
            clean_friendships, f_dupes = DuplicateCleaner.clean_pair_duplicates(
                data_work["friendships"], ("user_id", "friend_id"), "Friendship"
            )
            data_work["friendships"] = clean_friendships
            stats.duplicates_removed += f_dupes

        if "watchlists" in data_work:
            clean_watchlists, w_dupes = DuplicateCleaner.clean_pair_duplicates(
                data_work["watchlists"], ("user_id", "movie_id"), "Watchlist"
            )
            data_work["watchlists"] = clean_watchlists
            stats.duplicates_removed += w_dupes

        # Internal list attribute deduplication
        if "users" in data_work:
            users_deduped, u_internal = DuplicateCleaner.clean_user_internal_duplicates(
                data_work["users"]
            )
            data_work["users"] = users_deduped
            stats.internal_dupes_removed += u_internal

        if "movies" in data_work:
            movies_deduped, m_internal = DuplicateCleaner.clean_movie_internal_duplicates(
                data_work["movies"]
            )
            data_work["movies"] = movies_deduped
            stats.internal_dupes_removed += m_internal

        # Step 5: Relationship Validation
        data_work, broken_refs = RelationshipValidator.validate_relationships(data_work)
        stats.broken_references_removed += broken_refs

        # Step 6: Feature Engineering
        data_work, feat_cnt = FeatureEngineer.apply_feature_engineering(data_work)
        stats.features_created += feat_cnt

        # Step 7: Save Cleaned Datasets to data/cleaned/
        self.cleaned_dir.mkdir(parents=True, exist_ok=True)
        for name, records in data_work.items():
            out_file = self.cleaned_dir / f"{name}.json"
            FileLoader.save_json(records, out_file)
            stats.records_saved[name] = len(records)

        stats.elapsed_seconds = round(time.time() - start_time, 2)

        # Step 8: Generate Reports
        if generate_reports:
            ReportGenerator.generate_reports(stats, self.reports_dir)

        logger.info("=" * 60)
        logger.info(
            f"DATA CLEANING PIPELINE COMPLETED SUCCESSFULLY IN {stats.elapsed_seconds}s"
        )
        logger.info("=" * 60)

        return data_work, stats
