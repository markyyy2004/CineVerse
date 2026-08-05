"""Text normalization module for CineVerse Data Cleaning Engine."""

import re
from typing import Any, Dict, List, Tuple
from src.data_cleaning.cleaner_utils import logger

GENRE_MAP = {
    "sci fi": "Sci-Fi",
    "sci-fi": "Sci-Fi",
    "science fiction": "Sci-Fi",
    "scifi": "Sci-Fi",
    "action": "Action",
    "drama": "Drama",
    "comedy": "Comedy",
    "thriller": "Thriller",
    "romance": "Romance",
    "horror": "Horror",
    "animation": "Animation",
    "adventure": "Adventure",
    "mystery": "Mystery",
    "crime": "Crime",
    "fantasy": "Fantasy",
}


class Normalizer:
    """Provides methods for string, name, genre, and text field normalization."""

    @staticmethod
    def normalize_text(text: str) -> str:
        """Strips leading/trailing whitespace and compresses multiple spaces."""
        if not text:
            return ""
        return re.sub(r"\s+", " ", str(text).strip())

    @staticmethod
    def normalize_name(name: str) -> str:
        """Normalizes person names to Title Case."""
        clean = Normalizer.normalize_text(name)
        if not clean:
            return ""
        return clean.title()

    @staticmethod
    def normalize_title(title: str) -> str:
        """Normalizes movie titles to Title Case."""
        clean = Normalizer.normalize_text(title)
        if not clean:
            return ""
        return clean.title()

    @staticmethod
    def normalize_genre_name(genre_name: str) -> str:
        """Standardizes genre names."""
        clean = Normalizer.normalize_text(genre_name)
        lower = clean.lower()
        return GENRE_MAP.get(lower, clean.title())

    @staticmethod
    def normalize_datasets(
        datasets: Dict[str, List[Dict[str, Any]]]
    ) -> Tuple[Dict[str, List[Dict[str, Any]]], int]:
        """Applies normalization across string fields in all datasets.

        Returns:
            Tuple of (normalized_datasets, count_of_normalized_fields).
        """
        logger.info("Normalizer: Applying text normalization across datasets...")
        normalized_count = 0

        # 1. Users
        for user in datasets.get("users", []):
            if "username" in user:
                user["username"] = Normalizer.normalize_text(user["username"]).lower()
                normalized_count += 1
            if "full_name" in user:
                user["full_name"] = Normalizer.normalize_name(user["full_name"])
                normalized_count += 1
            if "bio" in user:
                user["bio"] = Normalizer.normalize_text(user["bio"])
                normalized_count += 1

        # 2. Movies
        for movie in datasets.get("movies", []):
            if "title" in movie:
                movie["title"] = Normalizer.normalize_title(movie["title"])
                normalized_count += 1

        # 3. Actors & Directors
        for person in datasets.get("actors", []) + datasets.get("directors", []):
            if "name" in person:
                person["name"] = Normalizer.normalize_name(person["name"])
                normalized_count += 1

        # 4. Genres
        for genre in datasets.get("genres", []):
            if "name" in genre:
                genre["name"] = Normalizer.normalize_genre_name(genre["name"])
                normalized_count += 1
            if "description" in genre:
                genre["description"] = Normalizer.normalize_text(genre["description"])
                normalized_count += 1

        # 5. Communities
        for community in datasets.get("communities", []):
            if "name" in community:
                community["name"] = Normalizer.normalize_text(community["name"])
                normalized_count += 1
            if "description" in community:
                community["description"] = Normalizer.normalize_text(community["description"])
                normalized_count += 1

        # 6. Reviews
        for review in datasets.get("reviews", []):
            if "review" in review:
                review["review"] = Normalizer.normalize_text(review["review"])
                normalized_count += 1
            elif "review_text" in review:
                review["review_text"] = Normalizer.normalize_text(review["review_text"])
                normalized_count += 1

        logger.info(f"Normalizer: Text normalization complete. Applied {normalized_count} field normalizations.")
        return datasets, normalized_count
