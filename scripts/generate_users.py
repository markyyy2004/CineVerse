"""Generator script for CineVerse synthetic User dataset.

Generates:
- data/raw/users.json (5,000 records)
And synchronizes member counts in:
- data/raw/communities.json
"""

import random
import sys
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
)
from scripts.generate_communities import generate_communities
from scripts.generate_movies import generate_movies
from scripts.utils import (
    FIRST_NAMES,
    LAST_NAMES,
    load_json,
    print_generation_summary,
    random_date,
    save_json,
)

BIOS = [
    "Film buff, cinephile, and weekend movie reviewer.",
    "Sci-Fi lover and space opera fan.",
    "Huge fan of Christopher Nolan, Denis Villeneuve, and epic storytelling.",
    "Classic cinema enthusiast and 80s movie collector.",
    "Binge watcher of psychological thrillers and crime dramas.",
    "Animation admirer and Studio Ghibli devotee.",
    "Horror movie night host and monster film enthusiast.",
    "Indie film lover searching for hidden cinematic gems.",
    "Action movie adrenaline junkie.",
    "Documentary enthusiast exploring real-world stories."
]


def generate_users(seed: int = RANDOM_SEED) -> List[Dict[str, Any]]:
    """Generates synthetic user records and updates community member counts.

    Args:
        seed: Random seed for reproducibility.

    Returns:
        List of user dictionary records.
    """
    random.seed(seed + 4)

    # Ensure movies and communities exist
    try:
        movies = load_json("movies.json")
    except FileNotFoundError:
        movies = generate_movies(seed)

    try:
        communities = load_json("communities.json")
    except FileNotFoundError:
        communities = generate_communities(seed)

    # Pre-index movies by genre for realistic watch history generation
    movies_by_genre: Dict[int, List[int]] = {g: [] for g in range(1, NUM_GENRES + 1)}
    for m in movies:
        for g_id in m.get("genre_ids", []):
            if g_id in movies_by_genre:
                movies_by_genre[g_id].append(m["id"])

    users: List[Dict[str, Any]] = []
    community_member_counts: Dict[int, int] = {c["id"]: 0 for c in communities}
    used_usernames: Set[str] = set()

    for i in range(1, NUM_USERS + 1):
        first = FIRST_NAMES[(i - 1) % len(FIRST_NAMES)]
        last = LAST_NAMES[(i * 13) % len(LAST_NAMES)]
        full_name = f"{first} {last}"

        username = f"{first.lower()}_{last.lower()}_{i}"
        if username in used_usernames:
            username = f"user_{first.lower()}_{i}"
        used_usernames.add(username)

        age = random.randint(14, 80)
        country_id = random.randint(1, NUM_COUNTRIES)
        language_id = random.randint(1, NUM_LANGUAGES)

        # Favorite genres (3 to 8)
        num_fav_genres = random.randint(3, 8)
        favorite_genres = sorted(random.sample(range(1, NUM_GENRES + 1), num_fav_genres))

        # Favorite actors (2 to 10)
        num_fav_actors = random.randint(2, 10)
        favorite_actors = sorted(random.sample(range(1, NUM_ACTORS + 1), num_fav_actors))

        # Favorite directors (1 to 5)
        num_fav_directors = random.randint(1, 5)
        favorite_directors = sorted(random.sample(range(1, NUM_DIRECTORS + 1), num_fav_directors))

        # Watched movies (10 to 250) - weighted towards favorite genres
        num_watched = random.randint(10, 250)
        candidate_movies: Set[int] = set()
        for g in favorite_genres:
            genre_m = movies_by_genre.get(g, [])
            if genre_m:
                candidate_movies.update(random.sample(genre_m, min(len(genre_m), num_watched // len(favorite_genres) + 5)))

        if len(candidate_movies) < num_watched:
            # Top up with random movies
            remaining = num_watched - len(candidate_movies)
            all_movie_ids = list(range(1, NUM_MOVIES + 1))
            candidate_movies.update(random.sample(all_movie_ids, min(remaining, len(all_movie_ids))))

        watched_movies = sorted(random.sample(list(candidate_movies), min(len(candidate_movies), num_watched)))

        # Watchlist (5 to 30 movies, strictly disjoint from watched_movies)
        unwatched_pool = [m_id for m_id in range(1, NUM_MOVIES + 1) if m_id not in set(watched_movies)]
        num_watchlist = random.randint(5, 30)
        watchlist = sorted(random.sample(unwatched_pool, min(len(unwatched_pool), num_watchlist)))

        # Joined communities (2 to 15)
        num_communities = random.randint(2, 15)
        joined_communities = sorted(random.sample(range(1, NUM_COMMUNITIES + 1), num_communities))
        for c_id in joined_communities:
            community_member_counts[c_id] += 1

        bio = BIOS[(i - 1) % len(BIOS)]
        created_at = random_date(2020, 2025)

        users.append({
            "id": i,
            "username": username,
            "full_name": full_name,
            "age": age,
            "country_id": country_id,
            "language_id": language_id,
            "friends": [],  # Will be populated when friendships are generated
            "favorite_genres": favorite_genres,
            "favorite_actors": favorite_actors,
            "favorite_directors": favorite_directors,
            "watched_movies": watched_movies,
            "watchlist": watchlist,
            "joined_communities": joined_communities,
            "bio": bio,
            "created_at": created_at,
        })

    save_json(users, "users.json")
    print_generation_summary("Users", len(users), "users.json")

    # Update member_count in communities
    for c in communities:
        c["member_count"] = community_member_counts.get(c["id"], 0)
    save_json(communities, "communities.json")

    return users


if __name__ == "__main__":
    generate_users()
