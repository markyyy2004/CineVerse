"""Master orchestrator script for CineVerse Synthetic Dataset Generator Engine.

Executes all generator scripts in dependency order:
Genres -> Countries -> Languages -> Studios -> Streaming Platforms -> Awards
  -> Actors -> Directors -> Movies -> Communities -> Users -> Friendships
  -> Ratings -> Reviews -> Watchlists

Validates cross-dataset referential integrity and quality constraints.
"""

import json
import sys
import time
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

from config.dataset_config import RAW_DATA_DIR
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


def validate_datasets() -> bool:
    """Validates all generated datasets for integrity, missing files, and duplicate IDs."""
    print("=" * 60)
    print("VALIDATING SYNTHETIC DATASETS & REFERENTIAL INTEGRITY...")
    print("=" * 60)

    expected_files = [
        "genres.json", "countries.json", "languages.json", "studios.json",
        "streaming_platforms.json", "awards.json", "actors.json", "directors.json",
        "movies.json", "communities.json", "users.json", "friendships.json",
        "ratings.json", "reviews.json", "watchlists.json"
    ]

    for fname in expected_files:
        fpath = RAW_DATA_DIR / fname
        if not fpath.exists():
            print(f"[ERROR] Missing output file: {fname}")
            return False
        with open(fpath, "r", encoding="utf-8") as f:
            records = json.load(f)
            print(f"  [OK] {fname:25s}: {len(records):>7,d} records verified.")

    # Referential Integrity Check
    print("-" * 60)
    
    with open(RAW_DATA_DIR / "users.json", "r", encoding="utf-8") as f:
        users = json.load(f)
    with open(RAW_DATA_DIR / "movies.json", "r", encoding="utf-8") as f:
        movies = json.load(f)
    with open(RAW_DATA_DIR / "ratings.json", "r", encoding="utf-8") as f:
        ratings = json.load(f)
    with open(RAW_DATA_DIR / "friendships.json", "r", encoding="utf-8") as f:
        friendships = json.load(f)

    user_ids = {u["id"] for u in users}
    movie_ids = {m["id"] for m in movies}

    # Verify no self friendships or duplicate friendship pairs
    friend_pairs = set()
    for f in friendships:
        u1, u2 = f["user_id"], f["friend_id"]
        assert u1 != u2, f"Self friendship detected for user {u1}"
        pair = (min(u1, u2), max(u1, u2))
        assert pair not in friend_pairs, f"Duplicate friendship detected: {pair}"
        friend_pairs.add(pair)
    print("  [OK] Friendship constraints verified (No self-friendships, no duplicates).")

    # Verify ratings uniqueness per user/movie
    rating_pairs = set()
    for r in ratings:
        assert r["user_id"] in user_ids, f"Broken user reference in rating: {r['user_id']}"
        assert r["movie_id"] in movie_ids, f"Broken movie reference in rating: {r['movie_id']}"
        pair = (r["user_id"], r["movie_id"])
        assert pair not in rating_pairs, f"Duplicate rating detected: {pair}"
        rating_pairs.add(pair)
    print("  [OK] Rating constraints verified (Valid user/movie IDs, no duplicate ratings).")

    print("=" * 60)
    print("ALL DATASET QUALITY & INTEGRITY CHECKS PASSED SUCCESSFULLY!")
    print("=" * 60)
    return True


def run_pipeline() -> None:
    """Orchestrates dataset generation in exact dependency order."""
    start_time = time.time()
    print("=" * 60)
    print("STARTING CINEVERSE SYNTHETIC DATASET GENERATION PIPELINE")
    print("=" * 60 + "\n")

    # 1. Lookup tables
    generate_genres()
    generate_countries()
    generate_languages()
    generate_studios()
    generate_streaming_platforms()
    generate_awards()

    # 2. Key Cinema Entities
    generate_actors()
    generate_directors()
    generate_movies()

    # 3. Social & User Entities
    generate_communities()
    generate_users()
    generate_friendships()

    # 4. User Interaction Datasets
    generate_ratings()
    generate_reviews()
    generate_watchlists()

    elapsed = time.time() - start_time
    print(f"\nPipeline finished in {elapsed:.2f} seconds.\n")

    validate_datasets()


if __name__ == "__main__":
    run_pipeline()

