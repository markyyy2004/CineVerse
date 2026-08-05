"""Generator script for CineVerse synthetic Friendship dataset.

Generates:
- data/raw/friendships.json (60,000 records)
And updates friends lists in:
- data/raw/users.json
"""

import random
import sys
from pathlib import Path
from typing import Any, Dict, List, Set, Tuple

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

from config.dataset_config import NUM_FRIENDSHIPS, NUM_USERS, RANDOM_SEED
from scripts.generate_users import generate_users
from scripts.utils import load_json, print_generation_summary, save_json


def generate_friendships(seed: int = RANDOM_SEED) -> List[Dict[str, Any]]:
    """Generates synthetic friendship records and updates user friends lists.

    Args:
        seed: Random seed for reproducibility.

    Returns:
        List of friendship dictionary records.
    """
    random.seed(seed + 5)

    try:
        users = load_json("users.json")
    except FileNotFoundError:
        users = generate_users(seed)

    user_friends_map: Dict[int, Set[int]] = {u["id"]: set() for u in users}
    friendships_set: Set[Tuple[int, int]] = set()

    # Step 1: Assign 2 to 15 initial friends for each user
    for u1 in range(1, NUM_USERS + 1):
        target_friends = random.randint(2, 15)
        attempts = 0
        while len(user_friends_map[u1]) < target_friends and len(friendships_set) < NUM_FRIENDSHIPS and attempts < 50:
            attempts += 1
            u2 = random.randint(1, NUM_USERS)
            if u1 == u2 or u2 in user_friends_map[u1]:
                continue

            user_friends_map[u1].add(u2)
            friendships_set.add((u1, u2))

    # Step 2: Top up until exactly NUM_FRIENDSHIPS records are reached
    attempts = 0
    max_attempts = NUM_FRIENDSHIPS * 100
    while len(friendships_set) < NUM_FRIENDSHIPS and attempts < max_attempts:
        attempts += 1
        u1 = random.randint(1, NUM_USERS)
        if len(user_friends_map[u1]) >= 30:
            continue
        u2 = random.randint(1, NUM_USERS)
        if u1 == u2 or u2 in user_friends_map[u1]:
            continue

        user_friends_map[u1].add(u2)
        friendships_set.add((u1, u2))

    # Format friendship records
    friendships: List[Dict[str, Any]] = [
        {"user_id": pair[0], "friend_id": pair[1]} for pair in friendships_set
    ]

    save_json(friendships, "friendships.json")
    print_generation_summary("Friendships", len(friendships), "friendships.json")

    # Update users.json with synchronized friends lists
    for u in users:
        u["friends"] = sorted(list(user_friends_map.get(u["id"], set())))
    save_json(users, "users.json")

    return friendships


if __name__ == "__main__":
    generate_friendships()
