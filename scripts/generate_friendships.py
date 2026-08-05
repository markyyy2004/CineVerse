"""Generator script for Friendships dataset.

Generates:
- friendships.json (60,000 records)
Updates/Harmonizes:
- users.json (ensures friends field aligns 100%)
"""

import json
import random
import sys
from pathlib import Path
from typing import Any, Dict, List, Set, Tuple

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

from config.dataset_config import (
    NUM_FRIENDSHIPS,
    NUM_USERS,
    RANDOM_SEED,
    RAW_DATA_DIR,
)


def generate_friendships() -> List[Dict[str, Any]]:
    """Generates synthetic friendship pairs dataset and harmonizes users.json."""
    random.seed(RANDOM_SEED)

    users_path = RAW_DATA_DIR / "users.json"
    users_data = []
    friendship_pairs: Set[Tuple[int, int]] = set()

    if users_path.exists():
        with open(users_path, "r", encoding="utf-8") as f:
            users_data = json.load(f)

        for user in users_data:
            u1 = user["id"]
            for u2 in user.get("friends", []):
                if u1 != u2:
                    pair = (min(u1, u2), max(u1, u2))
                    friendship_pairs.add(pair)

    # Top up to NUM_FRIENDSHIPS if needed
    while len(friendship_pairs) < NUM_FRIENDSHIPS:
        u1 = random.randint(1, NUM_USERS)
        u2 = random.randint(1, NUM_USERS)
        if u1 != u2:
            friendship_pairs.add((min(u1, u2), max(u1, u2)))

    # If exceeding, sample down to exact NUM_FRIENDSHIPS
    sorted_pairs = sorted(list(friendship_pairs))
    if len(sorted_pairs) > NUM_FRIENDSHIPS:
        sorted_pairs = sorted(random.sample(sorted_pairs, NUM_FRIENDSHIPS))

    friendships = [
        {"user_id": u1, "friend_id": u2}
        for u1, u2 in sorted_pairs
    ]

    RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)
    filepath = RAW_DATA_DIR / "friendships.json"
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(friendships, f, indent=2, ensure_ascii=False)

    print(f"Generating Friendships...\n[====================] 100%\n{len(friendships)} Friendships Generated\nSaved to {filepath.relative_to(BASE_DIR)}\n")

    # Update users.json with final harmonized friends list
    if users_data:
        user_friends_map: Dict[int, List[int]] = {user["id"]: [] for user in users_data}
        for u1, u2 in sorted_pairs:
            user_friends_map[u1].append(u2)
            user_friends_map[u2].append(u1)

        for user in users_data:
            u_id = user["id"]
            user["friends"] = sorted(list(set(user_friends_map.get(u_id, []))))

        with open(users_path, "w", encoding="utf-8") as f:
            json.dump(users_data, f, indent=2, ensure_ascii=False)

    return friendships


if __name__ == "__main__":
    generate_friendships()
