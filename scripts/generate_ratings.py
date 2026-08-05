"""Generator script for Ratings dataset.

Generates:
- ratings.json (100,000 records)
"""

import json
import random
import sys
from pathlib import Path
from typing import Any, Dict, List, Set, Tuple

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

from config.dataset_config import (
    NUM_MOVIES,
    NUM_RATINGS,
    NUM_USERS,
    RANDOM_SEED,
    RAW_DATA_DIR,
)


def generate_rating_value() -> float:
    """Generates realistic rating score skewed towards higher ratings (1.0 to 5.0, 1 decimal place)."""
    # Gaussian distribution centered at 4.0 with stddev 0.75
    val = random.normalvariate(4.0, 0.75)
    clamped = max(1.0, min(5.0, val))
    return round(clamped, 1)


def generate_ratings() -> List[Dict[str, Any]]:
    """Generates synthetic movie ratings dataset."""
    random.seed(RANDOM_SEED)

    users_path = RAW_DATA_DIR / "users.json"
    user_watched_map: Dict[int, List[int]] = {}

    if users_path.exists():
        with open(users_path, "r", encoding="utf-8") as f:
            users_data = json.load(f)
        for user in users_data:
            user_watched_map[user["id"]] = user.get("watched_movies", [])

    rated_pairs: Set[Tuple[int, int]] = set()
    ratings = []

    # First pass: sample from watched movies for each user
    user_ids = list(range(1, NUM_USERS + 1))
    random.shuffle(user_ids)

    for u_id in user_ids:
        watched = user_watched_map.get(u_id, [])
        if not watched:
            continue
        # Take a subset of watched movies to rate
        num_to_rate = min(len(watched), random.randint(5, 50))
        sample_movies = random.sample(watched, num_to_rate)

        for m_id in sample_movies:
            if (u_id, m_id) not in rated_pairs:
                rated_pairs.add((u_id, m_id))
                ratings.append({
                    "user_id": u_id,
                    "movie_id": m_id,
                    "rating": generate_rating_value()
                })
                if len(ratings) >= NUM_RATINGS:
                    break
        if len(ratings) >= NUM_RATINGS:
            break

    # Second pass: if under NUM_RATINGS, fill remaining from watched or random movies
    while len(ratings) < NUM_RATINGS:
        u_id = random.randint(1, NUM_USERS)
        watched = user_watched_map.get(u_id, [])
        if watched:
            m_id = random.choice(watched)
        else:
            m_id = random.randint(1, NUM_MOVIES)

        if (u_id, m_id) not in rated_pairs:
            rated_pairs.add((u_id, m_id))
            ratings.append({
                "user_id": u_id,
                "movie_id": m_id,
                "rating": generate_rating_value()
            })

    RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)
    filepath = RAW_DATA_DIR / "ratings.json"
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(ratings, f, indent=2, ensure_ascii=False)

    print(f"Generating Ratings...\n[====================] 100%\n{len(ratings)} Ratings Generated\nSaved to {filepath.relative_to(BASE_DIR)}\n")
    return ratings


if __name__ == "__main__":
    generate_ratings()
