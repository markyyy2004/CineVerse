"""Generator script for Communities dataset.

Generates:
- communities.json (500 records)
"""

import json
import random
import sys
from pathlib import Path
from typing import Any, Dict, List

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

from config.dataset_config import (
    NUM_COMMUNITIES,
    NUM_GENRES,
    NUM_MOVIES,
    RANDOM_SEED,
    RAW_DATA_DIR,
)

COMMUNITY_TYPES = [
    "Enthusiasts", "Lovers", "Buffs", "Society", "Club", "Fanatics", "Guild",
    "Circle", "Network", "Alliance", "Appreciators", "Watch Party", "Discussion Group"
]

COMMUNITY_SUBJECTS = [
    "Sci-Fi & Cyberpunk", "Classic Cinema", "Indie Film", "80s Action", "Noir & Mystery",
    "Anime & Animation", "Horror & Gore", "Supernatural Thrillers", "Documentary Lovers",
    "Psychological Cinema", "Space Opera Fans", "Modern Blockbusters", "Cult Classics",
    "International Cinema", "Asian Cinema", "European Art House", "Sundance Picks"
]


def generate_communities() -> List[Dict[str, Any]]:
    """Generates synthetic movie communities dataset."""
    random.seed(RANDOM_SEED)

    communities = []
    for i in range(1, NUM_COMMUNITIES + 1):
        subj = COMMUNITY_SUBJECTS[(i - 1) % len(COMMUNITY_SUBJECTS)]
        ctype = COMMUNITY_TYPES[(i - 1) % len(COMMUNITY_TYPES)]
        name = f"{subj} {ctype}" if i <= len(COMMUNITY_SUBJECTS) * len(COMMUNITY_TYPES) else f"{subj} {ctype} #{i}"
        
        description = f"Official community hub dedicated to {subj.lower()} for film discussion, reviews, and watch parties."

        num_genres = random.randint(1, 3)
        genre_focus = sorted(random.sample(range(1, NUM_GENRES + 1), num_genres))

        num_movies = random.randint(1, 5)
        movie_focus = sorted(random.sample(range(1, NUM_MOVIES + 1), num_movies))

        member_count = random.randint(50, 15000)

        communities.append({
            "id": i,
            "name": name,
            "description": description,
            "genre_focus": genre_focus,
            "movie_focus": movie_focus,
            "member_count": member_count
        })

    RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)
    filepath = RAW_DATA_DIR / "communities.json"
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(communities, f, indent=2, ensure_ascii=False)

    print(f"Generating Communities...\n[====================] 100%\n{len(communities)} Communities Generated\nSaved to {filepath.relative_to(BASE_DIR)}\n")
    return communities


if __name__ == "__main__":
    generate_communities()
