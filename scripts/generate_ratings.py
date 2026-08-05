"""Generator script for CineVerse synthetic Rating dataset.

Generates:
- data/raw/ratings.json (100,000 records)
"""

import random
import sys
from pathlib import Path
from typing import Any, Dict, List, Set, Tuple

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

from config.dataset_config import NUM_RATINGS, NUM_USERS, RANDOM_SEED
from scripts.generate_users import generate_users
from scripts.utils import load_json, print_generation_summary, save_json


def generate_ratings(seed: int = RANDOM_SEED) -> List[Dict[str, Any]]:
    """Generates synthetic rating records.

    Args:
        seed: Random seed for reproducibility.

    Returns:
        List of rating dictionary records.
    """
    random.seed(seed + 6)

    try:
        users = load_json("users.json")
    except FileNotFoundError:
        users = generate_users(seed)

    user_watched_map: Dict[int, List[int]] = {u["id"]: u.get("watched_movies", []) for u in users}

    ratings: List[Dict[str, Any]] = []
    seen_pairs: Set[Tuple[int, int]] = set()

    # Step 1: Ensure every user gets a portion of their watched movies rated
    user_ids = list(range(1, len(users) + 1))
    
    # Pre-build candidate list of (user_id, movie_id) from watched_movies
    all_watched_pairs: List[Tuple[int, int]] = []
    for u_id, m_list in user_watched_map.items():
        for m_id in m_list:
            all_watched_pairs.append((u_id, m_id))

    random.shuffle(all_watched_pairs)

    target_count = min(NUM_RATINGS, len(all_watched_pairs))
    selected_pairs = all_watched_pairs[:target_count]

    for u_id, m_id in selected_pairs:
        # Skewed rating: Gaussian mean=3.9, std=0.8, clipped to [1.0, 5.0], rounded to 1 decimal place
        raw_val = random.gauss(3.9, 0.8)
        rating_val = round(max(1.0, min(5.0, raw_val)), 1)
        ratings.append({
            "user_id": u_id,
            "movie_id": m_id,
            "rating": rating_val,
        })
        seen_pairs.add((u_id, m_id))

    save_json(ratings, "ratings.json")
    print_generation_summary("Ratings", len(ratings), "ratings.json")
    return ratings


if __name__ == "__main__":
    generate_ratings()
