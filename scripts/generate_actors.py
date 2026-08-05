"""Generator script for Actors dataset.

Generates:
- actors.json (2,000 records)
"""

import json
import random
import sys
from pathlib import Path
from typing import Any, Dict, List

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

from config.dataset_config import (
    NUM_ACTORS,
    NUM_AWARDS,
    NUM_COUNTRIES,
    RANDOM_SEED,
    RAW_DATA_DIR,
)


FIRST_NAMES = [
    "Leonardo", "Scarlett", "Robert", "Meryl", "Brad", "Cate", "Denzel", "Emma",
    "Tom", "Natalie", "Christian", "Charlize", "Joaquin", "Viola", "Keanu", "Florence",
    "Cillian", "Margot", "Ryan", "Zendaya", "Timothée", "Saoirse", "Daniel", "Lupita",
    "Pedro", "Ana", "Oscar", "Jessica", "Mahershala", "Tilda", "Adam", "Penélope",
    "Javier", "Marion", "Mads", "Song", "Ken", "Tony", "Gong", "Dev", "Priyanka",
    "Irrfan", "Michelle", "Hiroyuki", "Bong", "Min-sik", "Doona", "Fan", "Yuh-jung",
    "Stellan", "Alexander", "Milla", "Guillermo", "Gael", "Diego", "Bérénice", "Tahar"
]

LAST_NAMES = [
    "DiCaprio", "Johansson", "Downey", "Streep", "Pitt", "Blanchett", "Washington", "Stone",
    "Hanks", "Portman", "Bale", "Theron", "Phoenix", "Davis", "Reeves", "Pugh",
    "Murphy", "Robbie", "Gosling", "Chalamet", "Ronan", "Day-Lewis", "Nyong'o",
    "Pascal", "de Armas", "Isaac", "Chastain", "Ali", "Swinton", "Driver", "Cruz",
    "Bardem", "Cotillard", "Mikkelsen", "Kang-ho", "Watanabe", "Leung", "Li", "Patel",
    "Chopra", "Khan", "Yeoh", "Sanada", "Choi", "Bae", "Bingbing", "Youn",
    "Skarsgård", "Jovovich", "Del Toro", "García", "Luna", "Bejo", "Rahim"
]


def generate_actors() -> List[Dict[str, Any]]:
    """Generates synthetic actors dataset."""
    random.seed(RANDOM_SEED)

    actors = []
    for i in range(1, NUM_ACTORS + 1):
        fn = random.choice(FIRST_NAMES)
        ln = random.choice(LAST_NAMES)
        name = f"{fn} {ln}"
        if i <= 50:  # Add uniqueness to avoid duplicates
            name = f"{fn} {ln}"
        else:
            name = f"{fn} {ln} {i}"

        birth_year = random.randint(1940, 2005)
        country_id = random.randint(1, NUM_COUNTRIES)
        
        # 0 to 4 awards randomly assigned
        num_awards = random.choices([0, 1, 2, 3, 4], weights=[0.5, 0.25, 0.15, 0.07, 0.03])[0]
        award_ids = sorted(random.sample(range(1, NUM_AWARDS + 1), num_awards))

        actors.append({
            "id": i,
            "name": name,
            "birth_year": birth_year,
            "country_id": country_id,
            "movie_ids": [],  # Populated during movie generation
            "award_ids": award_ids
        })

    RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)
    filepath = RAW_DATA_DIR / "actors.json"
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(actors, f, indent=2, ensure_ascii=False)

    print(f"Generating Actors...\n[====================] 100%\n{len(actors)} Actors Generated\nSaved to {filepath.relative_to(BASE_DIR)}\n")
    return actors


if __name__ == "__main__":
    generate_actors()
