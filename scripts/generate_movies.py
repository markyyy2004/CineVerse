"""Generator script for CineVerse synthetic Movie dataset.

Generates:
- data/raw/movies.json (10,000 records)
And synchronizes back-references in:
- data/raw/actors.json
- data/raw/directors.json
"""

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
)
from scripts.generate_actors import generate_actors
from scripts.generate_directors import generate_directors
from scripts.utils import MOVIE_NOUNS, MOVIE_PREFIXES, load_json, print_generation_summary, save_json


def generate_movies(seed: int = RANDOM_SEED) -> List[Dict[str, Any]]:
    """Generates synthetic movie records and updates back-references in actors and directors.

    Args:
        seed: Random seed for reproducibility.

    Returns:
        List of movie dictionary records.
    """
    random.seed(seed + 2)

    # Ensure actors and directors exist
    try:
        actors = load_json("actors.json")
    except FileNotFoundError:
        actors = generate_actors(seed)

    try:
        directors = load_json("directors.json")
    except FileNotFoundError:
        directors = generate_directors(seed)

    movies: List[Dict[str, Any]] = []
    
    # Track actor and director movie lists for back-reference sync
    actor_movie_map: Dict[int, List[int]] = {actor["id"]: [] for actor in actors}
    director_movie_map: Dict[int, List[int]] = {director["id"]: [] for director in directors}

    used_titles: set = set()

    for i in range(1, NUM_MOVIES + 1):
        prefix = MOVIE_PREFIXES[(i - 1) % len(MOVIE_PREFIXES)]
        noun = MOVIE_NOUNS[(i * 3) % len(MOVIE_NOUNS)]
        title = f"{prefix} {noun}"
        if title in used_titles:
            title = f"{prefix} {noun}: Chapter {i // len(MOVIE_NOUNS) + 1}"
        used_titles.add(title)

        release_year = random.randint(1970, 2026)
        
        # 2 to 4 genres
        num_genres = random.randint(2, 4)
        genre_ids = sorted(random.sample(range(1, NUM_GENRES + 1), num_genres))

        # 1 director
        director_id = random.randint(1, len(directors))

        # 5 to 20 actors
        num_actors = random.randint(5, min(20, len(actors)))
        actor_ids = sorted(random.sample(range(1, len(actors) + 1), num_actors))

        studio_id = random.randint(1, NUM_STUDIOS)
        language_id = random.randint(1, NUM_LANGUAGES)
        country_id = random.randint(1, NUM_COUNTRIES)
        runtime = random.randint(80, 210)

        # Skewed IMDb rating: mean 6.8, std dev 1.2, clipped to [1.0, 10.0]
        raw_rating = random.gauss(6.8, 1.2)
        imdb_rating = round(max(1.0, min(10.0, raw_rating)), 1)

        # Box office earnings
        box_office = random.randint(100000, 1500000000)

        # 1 to 5 streaming platforms
        num_platforms = random.randint(1, 5)
        streaming_platforms = sorted(random.sample(range(1, NUM_STREAMING_PLATFORMS + 1), num_platforms))

        # 0 to 5 awards
        num_awards = random.randint(0, 5)
        award_ids = sorted(random.sample(range(1, NUM_AWARDS + 1), num_awards))

        movie_record = {
            "id": i,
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
            "award_ids": award_ids,
        }
        movies.append(movie_record)

        # Record back-references
        director_movie_map[director_id].append(i)
        for actor_id in actor_ids:
            actor_movie_map[actor_id].append(i)

    # Save movies dataset
    save_json(movies, "movies.json")
    print_generation_summary("Movies", len(movies), "movies.json")

    # Update back-references in actors and directors
    for actor in actors:
        actor["movie_ids"] = actor_movie_map.get(actor["id"], [])
    save_json(actors, "actors.json")

    for director in directors:
        director["movie_ids"] = director_movie_map.get(director["id"], [])
    save_json(directors, "directors.json")

    return movies


if __name__ == "__main__":
    generate_movies()
