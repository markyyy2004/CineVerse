"""Generator script for Movies dataset.

Generates:
- movies.json (10,000 records)
Updates:
- actors.json (populates movie_ids)
- directors.json (populates movie_ids)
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
    NUM_DIRECTORS,
    NUM_GENRES,
    NUM_LANGUAGES,
    NUM_MOVIES,
    NUM_STREAMING_PLATFORMS,
    NUM_STUDIOS,
    RANDOM_SEED,
    RAW_DATA_DIR,
)

TITLE_PREFIXES = [
    "The Last", "Chronicles of", "Return of the", "Beyond the", "Shadow of",
    "Agent", "Project", "Legend of", "Whispers in the", "Echoes of", "Kingdom of",
    "Rise of the", "Secrets of", "The Dark", "Eternal", "Blade of", "City of",
    "Midnight", "Silent", "Lost", "Final", "The Great", "The Forgotten", "Phantom",
    "Tale of", "Order of the", "Infinite", "Rebellion of", "The Lone", "Edge of"
]

TITLE_NOUNS = [
    "Horizon", "Empire", "Odyssey", "Labyrinth", "Protocol", "Valhalla", "Sanctuary",
    "Specter", "Chronicle", "Phoenix", "Titan", "Vanguard", "Nexus", "Eclipse",
    "Serenade", "Mirage", "Covenant", "Requiem", "Dynasty", "Paradox", "Voyage",
    "Prophecy", "Sentinel", "Frontier", "Legacy", "Enigma", "Dawn", "Rogue", "Genesis"
]

TITLE_ADJECTIVES = [
    "Crimson", "Golden", "Frozen", "Obsidian", "Shattered", "Verdant", "Astral",
    "Starlight", "Celestial", "Spectral", "Iron", "Quantum", "Velvet", "Radiant",
    "Submerged", "Hollow", "Vivid", "Rebellious", "Galactic", "Infinite", "Shadowed"
]


def generate_title(index: int) -> str:
    """Generates realistic unique movie title."""
    p = TITLE_PREFIXES[index % len(TITLE_PREFIXES)]
    adj = TITLE_ADJECTIVES[(index // len(TITLE_PREFIXES)) % len(TITLE_ADJECTIVES)]
    n = TITLE_NOUNS[(index // (len(TITLE_PREFIXES) * len(TITLE_ADJECTIVES))) % len(TITLE_NOUNS)]
    
    if index % 3 == 0:
        return f"{p} {n}"
    elif index % 3 == 1:
        return f"{p} {adj} {n}"
    else:
        return f"{adj} {n} #{index}"


def generate_movies() -> List[Dict[str, Any]]:
    """Generates synthetic movies dataset and updates actor/director back-references."""
    random.seed(RANDOM_SEED)

    actor_movies_map: Dict[int, List[int]] = {i: [] for i in range(1, NUM_ACTORS + 1)}
    director_movies_map: Dict[int, List[int]] = {i: [] for i in range(1, NUM_DIRECTORS + 1)}

    movies = []
    for i in range(1, NUM_MOVIES + 1):
        movie_id = i
        title = generate_title(i)
        release_year = random.randint(1920, 2026)
        
        # 2 to 4 genres
        num_genres = random.randint(2, 4)
        genre_ids = sorted(random.sample(range(1, NUM_GENRES + 1), num_genres))

        # 1 director
        director_id = random.randint(1, NUM_DIRECTORS)
        director_movies_map[director_id].append(movie_id)

        # 5 to 20 actors
        num_actors = random.randint(5, 20)
        actor_ids = sorted(random.sample(range(1, NUM_ACTORS + 1), num_actors))
        for act_id in actor_ids:
            actor_movies_map[act_id].append(movie_id)

        studio_id = random.randint(1, NUM_STUDIOS)
        language_id = random.randint(1, NUM_LANGUAGES)
        country_id = random.randint(1, NUM_COUNTRIES)
        runtime = random.randint(70, 210)
        
        # Skewed IMDb rating (normal around 6.8, clamped [1.0, 9.8])
        raw_rating = random.normalvariate(6.8, 1.2)
        imdb_rating = round(max(1.0, min(9.8, raw_rating)), 1)
        
        box_office = random.choice([
            random.randint(50000, 5000000),         # Indie
            random.randint(5000000, 50000000),      # Mid-budget
            random.randint(50000000, 2500000000)    # Blockbuster
        ])

        # 1 to 5 streaming platforms
        num_platforms = random.randint(1, 5)
        streaming_platforms = sorted(random.sample(range(1, NUM_STREAMING_PLATFORMS + 1), num_platforms))

        # 0 to 5 awards
        num_awards = random.choices([0, 1, 2, 3, 4, 5], weights=[0.5, 0.25, 0.15, 0.06, 0.03, 0.01])[0]
        award_ids = sorted(random.sample(range(1, NUM_AWARDS + 1), num_awards))

        movies.append({
            "id": movie_id,
            "title": title,
            "release_year": release_year,
            "genre_ids": genre_ids,
            "director_id": director_id,
            "actor_ids": actor_ids,
            "studio_id": studio_id,
            "language_id": language_id,
            "country_id": country_id,
            "runtime": runtime,
            "imdb_rating": imdb_rating,
            "box_office": box_office,
            "streaming_platforms": streaming_platforms,
            "award_ids": award_ids
        })

    RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)
    
    # Save movies.json
    filepath = RAW_DATA_DIR / "movies.json"
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(movies, f, indent=2, ensure_ascii=False)

    print(f"Generating Movies...\n[====================] 100%\n{len(movies)} Movies Generated\nSaved to {filepath.relative_to(BASE_DIR)}\n")

    # Update back-references in actors.json
    actors_path = RAW_DATA_DIR / "actors.json"
    if actors_path.exists():
        with open(actors_path, "r", encoding="utf-8") as f:
            actors_data = json.load(f)
        for actor in actors_data:
            act_id = actor["id"]
            actor["movie_ids"] = sorted(actor_movies_map.get(act_id, []))
        with open(actors_path, "w", encoding="utf-8") as f:
            json.dump(actors_data, f, indent=2, ensure_ascii=False)

    # Update back-references in directors.json
    directors_path = RAW_DATA_DIR / "directors.json"
    if directors_path.exists():
        with open(directors_path, "r", encoding="utf-8") as f:
            directors_data = json.load(f)
        for director in directors_data:
            dir_id = director["id"]
            director["movie_ids"] = sorted(director_movies_map.get(dir_id, []))
        with open(directors_path, "w", encoding="utf-8") as f:
            json.dump(directors_data, f, indent=2, ensure_ascii=False)

    return movies


if __name__ == "__main__":
    generate_movies()
