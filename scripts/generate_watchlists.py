"""Generator script for Watchlists dataset.

Generates:
- watchlists.json (20,000 records)
"""

import json
import random
import sys
from datetime import datetime, timedelta
from pathlib import Path
from typing import Any, Dict, List, Set, Tuple

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

from config.dataset_config import (
    NUM_MOVIES,
    NUM_USERS,
    NUM_WATCHLISTS,
    RANDOM_SEED,
    RAW_DATA_DIR,
)


def generate_random_watchlist_date() -> str:
    """Generates random date between 2022-01-01 and 2026-02-01."""
    start = datetime(2022, 1, 1)
    end = datetime(2026, 2, 1)
    delta = end - start
    random_days = random.randint(0, delta.days)
    res_date = start + timedelta(days=random_days)
    return res_date.strftime("%Y-%m-%d")


def generate_watchlists() -> List[Dict[str, Any]]:
    """Generates synthetic user watchlists dataset."""
    random.seed(RANDOM_SEED)

    users_path = RAW_DATA_DIR / "users.json"
    user_watchlist_map: Dict[int, List[int]] = {}

    if users_path.exists():
        with open(users_path, "r", encoding="utf-8") as f:
            users_data = json.load(f)
        for user in users_data:
            user_watchlist_map[user["id"]] = user.get("watchlist", [])

    watchlists = []
    used_pairs: Set[Tuple[int, int]] = set()

    # Harvest from users.json watchlist entries
    for u_id in range(1, NUM_USERS + 1):
        w_movies = user_watchlist_map.get(u_id, [])
        for m_id in w_movies:
            if (u_id, m_id) not in used_pairs:
                used_pairs.add((u_id, m_id))
                watchlists.append({
                    "id": len(watchlists) + 1,
                    "user_id": u_id,
                    "movie_id": m_id,
                    "created_at": generate_random_watchlist_date()
                })
                if len(watchlists) >= NUM_WATCHLISTS:
                    break
        if len(watchlists) >= NUM_WATCHLISTS:
            break

    # Top up if below NUM_WATCHLISTS
    while len(watchlists) < NUM_WATCHLISTS:
        u_id = random.randint(1, NUM_USERS)
        m_id = random.randint(1, NUM_MOVIES)
        if (u_id, m_id) not in used_pairs:
            used_pairs.add((u_id, m_id))
            watchlists.append({
                "id": len(watchlists) + 1,
                "user_id": u_id,
                "movie_id": m_id,
                "created_at": generate_random_watchlist_date()
            })

    RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)
    filepath = RAW_DATA_DIR / "watchlists.json"
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(watchlists, f, indent=2, ensure_ascii=False)

    print(f"Generating Watchlists...\n[====================] 100%\n{len(watchlists)} Watchlists Generated\nSaved to {filepath.relative_to(BASE_DIR)}\n")
    return watchlists


if __name__ == "__main__":
    generate_watchlists()
