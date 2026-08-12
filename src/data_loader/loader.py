"""Central Data Access Layer (DAL) loader module for CineVerse.

Exposes high-level data access APIs with automatic caching, validation, and error logging.
"""

from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, cast

from config.settings import settings
from src.data_loader.cache import CacheManager
from src.data_loader.file_loader import FileLoader
from src.data_loader.logger import logger
from src.data_loader.validators import DatasetValidator


class DataLoader:
    """Production-grade Data Access Layer for reading, validating, and caching datasets."""

    DATASET_FILENAMES = {
        "users": "users.json",
        "movies": "movies.json",
        "actors": "actors.json",
        "directors": "directors.json",
        "communities": "communities.json",
        "ratings": "ratings.json",
        "reviews": "reviews.json",
        "friendships": "friendships.json",
        "watchlists": "watchlists.json",
        "countries": "countries.json",
        "languages": "languages.json",
        "genres": "genres.json",
    }

    def __init__(self, data_dir: Optional[Path] = None, use_cache: bool = True) -> None:
        """Initializes DataLoader.

        Args:
            data_dir: Path to raw dataset directory. Defaults to settings.RAW_DATA_DIR.
            use_cache: If True, uses in-memory caching for loaded datasets.
        """
        self.data_dir = data_dir or settings.RAW_DATA_DIR
        self.use_cache = use_cache
        self.cache = CacheManager()
        logger.info(f"DataLoader initialized. Data Directory: {self.data_dir}")

    def load_json(self, filename: str) -> List[Dict[str, Any]]:
        """Loads and parses a single JSON dataset file from data_dir.

        Args:
            filename: Name or relative path of the JSON file.

        Returns:
            List of parsed dictionary records.
        """
        file_path = self.data_dir / filename
        return FileLoader.load_json(file_path)

    def load_dataset(
        self, dataset_name: str, validate: bool = True, force_reload: bool = False
    ) -> List[Dict[str, Any]]:
        """Generic loader method for any entity dataset.

        Args:
            dataset_name: Name of dataset entity (e.g. 'users', 'movies').
            validate: Whether to run schema validation checks.
            force_reload: Bypass cache and re-read from disk.

        Returns:
            List of dictionary records.
        """
        clean_name = dataset_name.lower().removesuffix(".json")
        filename = self.DATASET_FILENAMES.get(clean_name, f"{clean_name}.json")

        if self.use_cache and not force_reload and self.cache.has(clean_name):
            logger.info(f"Returning cached data for '{clean_name}'.")
            cached = self.cache.get(clean_name)
            if cached is not None:
                return cast(List[Dict[str, Any]], cached)

        file_path = self.data_dir / filename
        data = FileLoader.load_json(file_path)

        if validate:
            self._validate_entity(clean_name, data)

        if self.use_cache:
            self.cache.set(clean_name, data)

        return data

    def _validate_entity(self, name: str, data: List[Dict[str, Any]]) -> None:
        """Internal router executing entity-specific validations."""
        validator_map: Dict[str, Callable[[List[Dict[str, Any]]], Any]] = {
            "users": DatasetValidator.validate_users,
            "movies": DatasetValidator.validate_movies,
            "actors": DatasetValidator.validate_actors,
            "directors": DatasetValidator.validate_directors,
            "communities": DatasetValidator.validate_communities,
            "ratings": DatasetValidator.validate_ratings,
            "reviews": DatasetValidator.validate_reviews,
            "friendships": DatasetValidator.validate_friendships,
            "watchlists": DatasetValidator.validate_watchlists,
        }
        validator_func = validator_map.get(name)
        if validator_func:
            validator_func(data)

    def load_users(
        self, validate: bool = True, force_reload: bool = False
    ) -> List[Dict[str, Any]]:
        """Loads user records."""
        return self.load_dataset("users", validate=validate, force_reload=force_reload)

    def load_movies(
        self, validate: bool = True, force_reload: bool = False
    ) -> List[Dict[str, Any]]:
        """Loads movie records."""
        return self.load_dataset("movies", validate=validate, force_reload=force_reload)

    def load_actors(
        self, validate: bool = True, force_reload: bool = False
    ) -> List[Dict[str, Any]]:
        """Loads actor records."""
        return self.load_dataset("actors", validate=validate, force_reload=force_reload)

    def load_directors(
        self, validate: bool = True, force_reload: bool = False
    ) -> List[Dict[str, Any]]:
        """Loads director records."""
        return self.load_dataset("directors", validate=validate, force_reload=force_reload)

    def load_genres(
        self, validate: bool = True, force_reload: bool = False
    ) -> List[Dict[str, Any]]:
        """Loads genre records."""
        return self.load_dataset("genres", validate=validate, force_reload=force_reload)

    def load_communities(
        self, validate: bool = True, force_reload: bool = False
    ) -> List[Dict[str, Any]]:
        """Loads community records."""
        return self.load_dataset("communities", validate=validate, force_reload=force_reload)

    def load_ratings(
        self, validate: bool = True, force_reload: bool = False
    ) -> List[Dict[str, Any]]:
        """Loads rating records."""
        return self.load_dataset("ratings", validate=validate, force_reload=force_reload)

    def load_reviews(
        self, validate: bool = True, force_reload: bool = False
    ) -> List[Dict[str, Any]]:
        """Loads review records."""
        return self.load_dataset("reviews", validate=validate, force_reload=force_reload)

    def load_friendships(
        self, validate: bool = True, force_reload: bool = False
    ) -> List[Dict[str, Any]]:
        """Loads friendship records."""
        return self.load_dataset("friendships", validate=validate, force_reload=force_reload)

    def load_watchlists(
        self, validate: bool = True, force_reload: bool = False
    ) -> List[Dict[str, Any]]:
        """Loads watchlist records."""
        return self.load_dataset("watchlists", validate=validate, force_reload=force_reload)

    def load_countries(
        self, validate: bool = True, force_reload: bool = False
    ) -> List[Dict[str, Any]]:
        """Loads country records."""
        return self.load_dataset("countries", validate=validate, force_reload=force_reload)

    def load_languages(
        self, validate: bool = True, force_reload: bool = False
    ) -> List[Dict[str, Any]]:
        """Loads language records."""
        return self.load_dataset("languages", validate=validate, force_reload=force_reload)

    def load_studios(
        self, validate: bool = True, force_reload: bool = False
    ) -> List[Dict[str, Any]]:
        """Loads studio records."""
        return self.load_dataset("studios", validate=validate, force_reload=force_reload)

    def load_streaming_platforms(
        self, validate: bool = True, force_reload: bool = False
    ) -> List[Dict[str, Any]]:
        """Loads streaming platform records."""
        return self.load_dataset("streaming_platforms", validate=validate, force_reload=force_reload)

    def load_awards(
        self, validate: bool = True, force_reload: bool = False
    ) -> List[Dict[str, Any]]:
        """Loads award records."""
        return self.load_dataset("awards", validate=validate, force_reload=force_reload)

    def load_all(
        self, validate: bool = True, force_reload: bool = False, ignore_missing: bool = False
    ) -> Dict[str, List[Dict[str, Any]]]:
        """Loads all available datasets into a dictionary mapped by entity key.

        Args:
            validate: Whether to run validation.
            force_reload: Forces re-reading from disk bypassing cache.
            ignore_missing: If True, skips files that do not exist on disk.

        Returns:
            Dict mapping dataset names to record lists.
        """
        logger.info("Loading all datasets into memory...")
        all_data = {}
        for key, filename in self.DATASET_FILENAMES.items():
            file_path = self.data_dir / filename
            if ignore_missing and not file_path.exists():
                logger.info(f"Skipping missing dataset '{key}' ({filename}).")
                continue
            all_data[key] = self.load_dataset(key, validate=validate, force_reload=force_reload)
        logger.info(f"Loaded {len(all_data)} datasets successfully.")
        return all_data

    def clear_cache(self) -> None:
        """Flushes the dataset memory cache."""
        self.cache.clear()

    def reload_data(self) -> Dict[str, List[Dict[str, Any]]]:
        """Flushes cache and reloads all datasets from disk."""
        self.clear_cache()
        return self.load_all(force_reload=True)

    def save_dataset(self, dataset_name: str, data: List[Dict[str, Any]]) -> Path:
        """Saves data payload back to disk and updates cache.

        Args:
            dataset_name: Target dataset key.
            data: List of dictionary records.

        Returns:
            Path object to written file.
        """
        clean_name = dataset_name.lower().removesuffix(".json")
        filename = self.DATASET_FILENAMES.get(clean_name, f"{clean_name}.json")
        file_path = self.data_dir / filename
        saved_path = FileLoader.save_json(data, file_path)
        if self.use_cache:
            self.cache.set(clean_name, data)
        return saved_path
