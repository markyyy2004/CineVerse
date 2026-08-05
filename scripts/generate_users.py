"""Generator script for Users dataset.

Generates:
- users.json (5,000 records)
"""

import json
import random
import sys
from datetime import datetime, timedelta
from pathlib import Path
from typing import Any, Dict, List, Set

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

from config.dataset_config import (
    NUM_ACTORS,
    NUM_COMMUNITIES,
    NUM_COUNTRIES,
    NUM_DIRECTORS,
    NUM_GENRES,
    NUM_LANGUAGES,
    NUM_MOVIES,
    NUM_USERS,
    RANDOM_SEED,
    RAW_DATA_DIR,
)

FIRST_NAMES = [
    "Alex", "Jordan", "Taylor", "Morgan", "Sam", "Chris", "Pat", "Riley", "Casey",
    "Dakota", "Avery", "Reese", "Quinn", "Skyler", "Jesse", "Rowan", "Hayden",
    "Emerson", "Finley", "Harper", "Logan", "Peyton", "Sawyer", "Shiloh", "Eden",
    "Liam", "Noah", "Oliver", "Elijah", "James", "William", "Benjamin", "Lucas",
    "Henry", "Alexander", "Mason", "Michael", "Ethan", "Daniel", "Jacob", "Logan",
    "Jackson", "Levi", "Sebastian", "Mateo", "Jack", "Owen", "Theodore", "Aiden",
    "Samuel", "Joseph", "John", "David", "Wyatt", "Matthew", "Luke", "Asher", "Carter",
    "Olivia", "Emma", "Charlotte", "Amelia", "Ava", "Sophia", "Isabella", "Mia",
    "Evelyn", "Harper", "Camila", "Gianna", "Abigail", "Luna", "Ella", "Elizabeth",
    "Sofia", "Emily", "Avery", "Mila", "Scarlett", "Eleanor", "Madison", "Layla"
]

LAST_NAMES = [
    "Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis",
    "Rodriguez", "Martinez", "Hernandez", "Lopez", "Gonzalez", "Wilson", "Anderson",
    "Thomas", "Taylor", "Moore", "Jackson", "Martin", "Lee", "Perez", "Thompson",
    "White", "Harris", "Sanchez", "Clark", "Ramirez", "Lewis", "Robinson", "Walker",
    "Young", "Allen", "King", "Wright", "Scott", "Torres", "Nguyen", "Hill", "Flores",
    "Green", "Adams", "Nelson", "Baker", "Hall", "Rivera", "Campbell", "Mitchell"
]

BIOS = [
    "Cinephile and Sci-Fi enthusiast.", "Passionate about 70s cinema and film noir.",
    "Binge watcher, reviewer, and movie trivia lover.", "Art house film lover and festival attendee.",
    "Action movie junkie and stunt lover.", "Horror enthusiast always seeking the next thrill.",
    "Documentary addict and indie film advocate.", "Marvel fan and comic book reader.",
    "Casual weekend moviegoer.", "Director fanboy / fangirl.", "Soundtrack collector and score lover."
]


def generate_random_date(start_year: int = 2020, end_year: int = 2026) -> str:
    """Generates a random ISO format date string."""
    start = datetime(start_year, 1, 1)
    end = datetime(end_year, 2, 1)
    delta = end - start
    random_days = random.randint(0, delta.days)
    res_date = start + timedelta(days=random_days)
    return res_date.strftime("%Y-%m-%d")


def generate_users() -> List[Dict[str, Any]]:
    """Generates synthetic user accounts with interconnected friends, watches, and preferences."""
    random.seed(RANDOM_SEED)

    # 1. Pre-generate symmetric friendships graph
    friends_adj: Dict[int, Set[int]] = {i: set() for i in range(1, NUM_USERS + 1)}
    for u in range(1, NUM_USERS + 1):
        target_friends_count = random.randint(2, 30)
        current_count = len(friends_adj[u])
        if current_count < target_friends_count:
            needed = target_friends_count - current_count
            candidates = [c for c in range(1, NUM_USERS + 1) if c != u and c not in friends_adj[u]]
            if candidates:
                chosen = random.sample(candidates, min(needed, len(candidates)))
                for f_id in chosen:
                    friends_adj[u].add(f_id)
                    friends_adj[f_id].add(u)

    # 2. Build user profiles
    users = []
    used_usernames: Set[str] = set()

    for i in range(1, NUM_USERS + 1):
        fn = random.choice(FIRST_NAMES)
        ln = random.choice(LAST_NAMES)
        full_name = f"{fn} {ln}"
        
        base_username = f"{fn.lower()}_{ln.lower()}"
        username = base_username
        suffix = 1
        while username in used_usernames:
            username = f"{base_username}_{suffix}"
            suffix += 1
        used_usernames.add(username)

        age = random.randint(15, 80)
        country_id = random.randint(1, NUM_COUNTRIES)
        language_id = random.randint(1, NUM_LANGUAGES)

        # Friends list (sorted)
        friends_list = sorted(list(friends_adj[i]))

        # Preferences
        num_genres = random.randint(3, 8)
        favorite_genres = sorted(random.sample(range(1, NUM_GENRES + 1), num_genres))

        num_actors = random.randint(2, 10)
        favorite_actors = sorted(random.sample(range(1, NUM_ACTORS + 1), num_actors))

        num_directors = random.randint(1, 5)
        favorite_directors = sorted(random.sample(range(1, NUM_DIRECTORS + 1), num_directors))

        # Watched movies (10 to 250)
        num_watched = random.randint(10, 250)
        watched_movies = sorted(random.sample(range(1, NUM_MOVIES + 1), num_watched))

        # Watchlist (4 to 40, disjoint from watched)
        unwatched = list(set(range(1, NUM_MOVIES + 1)) - set(watched_movies))
        num_watchlist = random.randint(4, min(40, len(unwatched)))
        watchlist = sorted(random.sample(unwatched, num_watchlist))

        # Communities (2 to 15)
        num_communities = random.randint(2, 15)
        joined_communities = sorted(random.sample(range(1, NUM_COMMUNITIES + 1), num_communities))

        bio = random.choice(BIOS)
        created_at = generate_random_date(2020, 2026)

        users.append({
            "id": i,
            "username": username,
            "full_name": full_name,
            "age": age,
            "country_id": country_id,
            "language_id": language_id,
            "friends": friends_list,
            "favorite_genres": favorite_genres,
            "favorite_actors": favorite_actors,
            "favorite_directors": favorite_directors,
            "watched_movies": watched_movies,
            "watchlist": watchlist,
            "joined_communities": joined_communities,
            "bio": bio,
            "created_at": created_at
        })

    RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)
    filepath = RAW_DATA_DIR / "users.json"
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(users, f, indent=2, ensure_ascii=False)

    print(f"Generating Users...\n[====================] 100%\n{len(users)} Users Generated\nSaved to {filepath.relative_to(BASE_DIR)}\n")
    return users


if __name__ == "__main__":
    generate_users()
