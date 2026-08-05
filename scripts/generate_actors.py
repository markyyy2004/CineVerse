"""Generator script for CineVerse synthetic Actor dataset.

Generates:
- data/raw/actors.json (2,000 records)
"""

import random
import sys
from pathlib import Path
from typing import Any, Dict, List

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

from config.dataset_config import NUM_ACTORS, NUM_AWARDS, NUM_COUNTRIES, RANDOM_SEED
from scripts.utils import FIRST_NAMES, LAST_NAMES, print_generation_summary, save_json


def generate_actors(seed: int = RANDOM_SEED) -> List[Dict[str, Any]]:
    """Generates synthetic actor records.

    Args:
        seed: Random seed for reproducibility.

    Returns:
        List of actor dictionary records.
    """
    random.seed(seed)

    actors: List[Dict[str, Any]] = []
    used_names: set = set()

    for i in range(1, NUM_ACTORS + 1):
        # Generate unique full names
        first = FIRST_NAMES[(i - 1) % len(FIRST_NAMES)]
        last = LAST_NAMES[((i - 1) * 7) % len(LAST_NAMES)]
        name = f"{first} {last}"
        
        # Ensure unique actor names
        counter = 1
        original_name = name
        while name in used_names:
            counter += 1
            name = f"{original_name} {counter}"
        used_names.add(name)

        birth_year = random.randint(1940, 2005)
        country_id = random.randint(1, NUM_COUNTRIES)
        
        # Sample 0 to 5 awards
        num_awards = random.randint(0, 5)
        award_ids = sorted(random.sample(range(1, NUM_AWARDS + 1), num_awards))

        actors.append({
            "id": i,
            "name": name,
            "birth_year": birth_year,
            "country_id": country_id,
            "movie_ids": [],  # Will be populated/synced when movies are generated
            "award_ids": award_ids,
        })

    save_json(actors, "actors.json")
    print_generation_summary("Actors", len(actors), "actors.json")
    return actors


if __name__ == "__main__":
    generate_actors()
