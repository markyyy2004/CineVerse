"""Generator script for CineVerse synthetic Community dataset.

Generates:
- data/raw/communities.json (500 records)
"""

import random
import sys
from pathlib import Path
from typing import Any, Dict, List

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

from config.dataset_config import NUM_COMMUNITIES, NUM_GENRES, NUM_MOVIES, RANDOM_SEED
from scripts.utils import print_generation_summary, save_json

COMMUNITY_TYPES = [
    "Enthusiasts", "Lovers", "Buffs", "Society", "Collective", "Club",
    "Circle", "Guild", "Fanatics", "Appreciators", "Network", "Alliance"
]

THEMES = [
    "Cinema", "Film", "Movie", "Blockbuster", "Indie", "Classic", "Cult",
    "Modern", "Retro", "Arthouse", "Global", "Visual Effects"
]


def generate_communities(seed: int = RANDOM_SEED) -> List[Dict[str, Any]]:
    """Generates synthetic community records.

    Args:
        seed: Random seed for reproducibility.

    Returns:
        List of community dictionary records.
    """
    random.seed(seed + 3)

    communities: List[Dict[str, Any]] = []
    used_names: set = set()

    for i in range(1, NUM_COMMUNITIES + 1):
        c_type = COMMUNITY_TYPES[(i - 1) % len(COMMUNITY_TYPES)]
        theme = THEMES[(i * 5) % len(THEMES)]
        
        # 1 to 3 genre focus
        num_genres = random.randint(1, 3)
        genre_focus = sorted(random.sample(range(1, NUM_GENRES + 1), num_genres))

        # 1 to 5 movie focus
        num_movies = random.randint(1, 5)
        movie_focus = sorted(random.sample(range(1, NUM_MOVIES + 1), num_movies))

        name = f"{theme} {c_type} #{i}"
        description = f"A dedicated community for {theme.lower()} {c_type.lower()} to discuss films, share reviews, and organize watch parties."

        communities.append({
            "id": i,
            "name": name,
            "description": description,
            "genre_focus": genre_focus,
            "movie_focus": movie_focus,
            "member_count": 0,  # Will be updated when users join communities
        })

    save_json(communities, "communities.json")
    print_generation_summary("Communities", len(communities), "communities.json")
    return communities


if __name__ == "__main__":
    generate_communities()
