"""Generator script for CineVerse synthetic Watchlist dataset.

Generates:
- data/raw/watchlists.json (20,000 records)
"""

import random
import sys
from pathlib import Path
from typing import Any, Dict, List, Set, Tuple

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

from config.dataset_config import NUM_WATCHLISTS, RANDOM_SEED
from scripts.generate_users import generate_users
from scripts.utils import load_json, print_generation_summary, random_date, save_json


def generate_watchlists(seed: int = RANDOM_SEED) -> List[Dict[str, Any]]:
    """Generates synthetic watchlist records.

    Args:
        seed: Random seed for reproducibility.

    Returns:
        List of watchlist dictionary records.
    """
    random.seed(seed + 8)

    try:
        users = load_json("users.json")
    except FileNotFoundError:
        users = generate_users(seed)

    user_watchlist_map: Dict[int, List[int]] = {u["id"]: u.get("watchlist", []) for u in users}

    all_pairs: List[Tuple[int, int]] = []
    for u_id, m_list in user_watchlist_map.items():
        for m_id in m_list:
            all_pairs.append((u_id, m_id))

    random.shuffle(all_pairs)

    target_count = min(NUM_WATCHLISTS, len(all_pairs))
    selected_pairs = all_pairs[:target_count]

    watchlists: List[Dict[str, Any]] = []
    for u_id, m_id in selected_pairs:
        added_at = random_date(2020, 2026)
        watchlists.append({
            "user_id": u_id,
            "movie_id": m_id,
            "added_at": added_at,
        })

    save_json(watchlists, "watchlists.json")
    print_generation_summary("Watchlists", len(watchlists), "watchlists.json")
    return watchlists


if __name__ == "__main__":
    generate_watchlists()
