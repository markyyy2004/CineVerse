"""Master Dataset Generator Orchestrator for CineVerse.

Executes dataset generators in the strict required dependency order:
1. Genres
2. Countries
3. Languages
4. Studios
5. Streaming Platforms
6. Awards
7. Actors
8. Directors
9. Movies
10. Communities
11. Users
12. Friendships
13. Ratings
14. Reviews
15. Watchlists
"""

import sys
import time
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

from config.dataset_config import (
    NUM_ACTORS,
    NUM_AWARDS,
    NUM_COMMUNITIES,
    NUM_COUNTRIES,
    NUM_DIRECTORS,
    NUM_FRIENDSHIPS,
    NUM_GENRES,
    NUM_LANGUAGES,
    NUM_MOVIES,
    NUM_RATINGS,
    NUM_REVIEWS,
    NUM_STREAMING_PLATFORMS,
    NUM_STUDIOS,
    NUM_USERS,
    NUM_WATCHLISTS,
    RANDOM_SEED,
    RAW_DATA_DIR,
)
from scripts.generate_actors import generate_actors
from scripts.generate_communities import generate_communities
from scripts.generate_directors import generate_directors
from scripts.generate_friendships import generate_friendships
from scripts.generate_lookups import (
    generate_awards,
    generate_countries,
    generate_genres,
    generate_languages,
    generate_streaming_platforms,
    generate_studios,
)
from scripts.generate_movies import generate_movies
from scripts.generate_ratings import generate_ratings
from scripts.generate_reviews import generate_reviews
from scripts.generate_users import generate_users
from scripts.generate_watchlists import generate_watchlists
from scripts.utils import load_json


def validate_dataset(filename: str, min_expected_count: int) -> None:
    """Validates that a generated dataset exists and meets record count requirements.

    Args:
        filename: Name of the JSON file in data/raw.
        min_expected_count: Minimum expected record count.

    Raises:
        ValueError: If validation fails.
    """
    data = load_json(filename)
    actual_count = len(data)
    if actual_count < min_expected_count:
        raise ValueError(
            f"Validation Failed: {filename} contains {actual_count} records, expected at least {min_expected_count}."
        )


def main() -> None:
    """Runs all dataset generators in strict dependency order."""
    start_time = time.time()
    print("=" * 60)
    print("Starting CineVerse Synthetic Dataset Generation Pipeline")
    print(f"Random Seed: {RANDOM_SEED}")
    print(f"Target Directory: {RAW_DATA_DIR.relative_to(BASE_DIR)}")
    print("=" * 60 + "\n")

    # 1. Genres
    generate_genres()
    validate_dataset("genres.json", NUM_GENRES)

    # 2. Countries
    generate_countries()
    validate_dataset("countries.json", NUM_COUNTRIES)

    # 3. Languages
    generate_languages()
    validate_dataset("languages.json", NUM_LANGUAGES)

    # 4. Studios
    generate_studios()
    validate_dataset("studios.json", NUM_STUDIOS)

    # 5. Streaming Platforms
    generate_streaming_platforms()
    validate_dataset("streaming_platforms.json", NUM_STREAMING_PLATFORMS)

    # 6. Awards
    generate_awards()
    validate_dataset("awards.json", NUM_AWARDS)

    # 7. Actors
    generate_actors()
    validate_dataset("actors.json", NUM_ACTORS)

    # 8. Directors
    generate_directors()
    validate_dataset("directors.json", NUM_DIRECTORS)

    # 9. Movies
    generate_movies()
    validate_dataset("movies.json", NUM_MOVIES)

    # 10. Communities
    generate_communities()
    validate_dataset("communities.json", NUM_COMMUNITIES)

    # 11. Users
    generate_users()
    validate_dataset("users.json", NUM_USERS)

    # 12. Friendships
    generate_friendships()
    validate_dataset("friendships.json", NUM_FRIENDSHIPS)

    # 13. Ratings
    generate_ratings()
    validate_dataset("ratings.json", NUM_RATINGS)

    # 14. Reviews
    generate_reviews()
    validate_dataset("reviews.json", NUM_REVIEWS)

    # 15. Watchlists
    generate_watchlists()
    validate_dataset("watchlists.json", NUM_WATCHLISTS)

    elapsed_time = round(time.time() - start_time, 2)
    print("=" * 60)
    print("ALL DATASETS GENERATED & VALIDATED SUCCESSFULLY!")
    print(f"Total Execution Time: {elapsed_time}s")
    print("=" * 60)


if __name__ == "__main__":
    main()
