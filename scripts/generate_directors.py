"""Generator script for Directors dataset.

Generates:
- directors.json (800 records)
"""

import json
import random
import sys
from pathlib import Path
from typing import Any, Dict, List

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

from config.dataset_config import (
    NUM_AWARDS,
    NUM_COUNTRIES,
    NUM_DIRECTORS,
    RANDOM_SEED,
    RAW_DATA_DIR,
)

DIRECTOR_FIRST_NAMES = [
    "Christopher", "Steven", "Quentin", "Martin", "Denis", "Guillermo", "Bong",
    "Greta", "Ridley", "James", "Hayao", "David", "Sofia", "Alfonso", "Park",
    "Stanley", "Alfred", "Akira", "Federico", "Pedro", "Wes", "Spike", "Chloe",
    "Jordan", "Taika", "Lana", "Lilly", "Sam", "Paul", "Damien", "Emerald",
    "Wong", "Sion", "Ryusuke", "Hirokazu", "Takashi", "Mamoru", "Satoshi"
]

DIRECTOR_LAST_NAMES = [
    "Nolan", "Spielberg", "Tarantino", "Scorsese", "Villeneuve", "del Toro", "Joon-ho",
    "Gerwig", "Scott", "Cameron", "Miyazaki", "Fincher", "Coppola", "Cuarón", "Chan-wook",
    "Kubrick", "Hitchcock", "Kurosawa", "Fellini", "Almodóvar", "Anderson", "Lee", "Zhao",
    "Peele", "Waititi", "Wachowski", "Mendes", "Thomas", "Chazelle", "Fennell",
    "Kar-wai", "Sono", "Hamaguchi", "Kore-eda", "Miike", "Hosoda", "Kon"
]


def generate_directors() -> List[Dict[str, Any]]:
    """Generates synthetic directors dataset."""
    random.seed(RANDOM_SEED)

    directors = []
    for i in range(1, NUM_DIRECTORS + 1):
        fn = random.choice(DIRECTOR_FIRST_NAMES)
        ln = random.choice(DIRECTOR_LAST_NAMES)
        name = f"{fn} {ln}" if i <= 40 else f"{fn} {ln} {i}"

        birth_year = random.randint(1930, 1995)
        country_id = random.randint(1, NUM_COUNTRIES)

        num_awards = random.choices([0, 1, 2, 3, 4, 5], weights=[0.4, 0.25, 0.18, 0.1, 0.05, 0.02])[0]
        award_ids = sorted(random.sample(range(1, NUM_AWARDS + 1), num_awards))

        directors.append({
            "id": i,
            "name": name,
            "birth_year": birth_year,
            "country_id": country_id,
            "movie_ids": [],  # Populated during movie generation
            "award_ids": award_ids
        })

    RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)
    filepath = RAW_DATA_DIR / "directors.json"
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(directors, f, indent=2, ensure_ascii=False)

    print(f"Generating Directors...\n[====================] 100%\n{len(directors)} Directors Generated\nSaved to {filepath.relative_to(BASE_DIR)}\n")
    return directors


if __name__ == "__main__":
    generate_directors()
