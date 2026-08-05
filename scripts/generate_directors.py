"""Generator script for CineVerse synthetic Director dataset.

Generates:
- data/raw/directors.json (800 records)
"""

import random
import sys
from pathlib import Path
from typing import Any, Dict, List

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

from config.dataset_config import NUM_AWARDS, NUM_COUNTRIES, NUM_DIRECTORS, RANDOM_SEED
from scripts.utils import FIRST_NAMES, LAST_NAMES, print_generation_summary, save_json


def generate_directors(seed: int = RANDOM_SEED) -> List[Dict[str, Any]]:
    """Generates synthetic director records.

    Args:
        seed: Random seed for reproducibility.

    Returns:
        List of director dictionary records.
    """
    random.seed(seed + 1)  # Offset seed for distinct director names

    directors: List[Dict[str, Any]] = []
    used_names: set = set()

    for i in range(1, NUM_DIRECTORS + 1):
        first = FIRST_NAMES[((i - 1) * 3) % len(FIRST_NAMES)]
        last = LAST_NAMES[((i - 1) * 11) % len(LAST_NAMES)]
        name = f"{first} {last}"

        counter = 1
        original_name = name
        while name in used_names:
            counter += 1
            name = f"{original_name} {counter}"
        used_names.add(name)

        birth_year = random.randint(1935, 1995)
        country_id = random.randint(1, NUM_COUNTRIES)
        
        num_awards = random.randint(0, 5)
        award_ids = sorted(random.sample(range(1, NUM_AWARDS + 1), num_awards))

        directors.append({
            "id": i,
            "name": name,
            "birth_year": birth_year,
            "country_id": country_id,
            "movie_ids": [],  # Will be populated when movies are generated
            "award_ids": award_ids,
        })

    save_json(directors, "directors.json")
    print_generation_summary("Directors", len(directors), "directors.json")
    return directors


if __name__ == "__main__":
    generate_directors()
