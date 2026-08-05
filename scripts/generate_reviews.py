"""Generator script for CineVerse synthetic Review dataset.

Generates:
- data/raw/reviews.json (50,000 records)
"""

import random
import sys
from pathlib import Path
from typing import Any, Dict, List, Set, Tuple

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

from config.dataset_config import NUM_REVIEWS, RANDOM_SEED
from scripts.generate_ratings import generate_ratings
from scripts.utils import (
    REVIEW_NEGATIVE,
    REVIEW_NEUTRAL,
    REVIEW_POSITIVE,
    load_json,
    print_generation_summary,
    random_date,
    save_json,
)

EXTENDED_SENTENCES = [
    "The lead actor delivered a performance that truly carried the entire film.",
    "Special mention must be given to the sound design and musical score, which heightened every key scene.",
    "While some subplots felt slightly extraneous, the main narrative arc remained strong throughout.",
    "The director's visual style was evident in every frame, creating an immersive atmosphere.",
    "Cinematography stood out with fantastic lighting and creative camera angles.",
    "The pacing during the middle act held up well, leading to an impactful emotional climax.",
    "Character dynamics felt authentic and added genuine depth to the overall conflict.",
    "Screenplay dialogue was crisp, sharp, and delivered with conviction by the supporting ensemble."
]


def build_review_text(rating: float) -> str:
    """Builds a realistic 15 to 300 word review text matching rating sentiment."""
    if rating >= 4.0:
        base = random.choice(REVIEW_POSITIVE)
    elif rating >= 3.0:
        base = random.choice(REVIEW_NEUTRAL)
    else:
        base = random.choice(REVIEW_NEGATIVE)

    # Append additional commentary sentences to reach target word length (15 to 300 words)
    extra_count = random.randint(1, 5)
    extra_sentences = random.sample(EXTENDED_SENTENCES, min(extra_count, len(EXTENDED_SENTENCES)))
    full_text = f"{base} {' '.join(extra_sentences)}"
    return full_text


def generate_reviews(seed: int = RANDOM_SEED) -> List[Dict[str, Any]]:
    """Generates synthetic review records from existing user ratings.

    Args:
        seed: Random seed for reproducibility.

    Returns:
        List of review dictionary records.
    """
    random.seed(seed + 7)

    try:
        ratings = load_json("ratings.json")
    except FileNotFoundError:
        ratings = generate_ratings(seed)

    reviews: List[Dict[str, Any]] = []
    
    # Shuffle ratings to select 50,000 distinct (user_id, movie_id) pairs
    ratings_pool = list(ratings)
    random.shuffle(ratings_pool)

    target_count = min(NUM_REVIEWS, len(ratings_pool))
    selected_ratings = ratings_pool[:target_count]

    for i, r in enumerate(selected_ratings, start=1):
        u_id = r["user_id"]
        m_id = r["movie_id"]
        rating_score = r["rating"]
        
        review_text = build_review_text(rating_score)
        
        # Likes: exponential-like distribution (most 0-20, occasional 50-500)
        likes = int(random.expovariate(0.08))
        likes = min(500, max(0, likes))

        created_at = random_date(2018, 2026)

        reviews.append({
            "id": i,
            "user_id": u_id,
            "movie_id": m_id,
            "rating": rating_score,
            "review": review_text,
            "likes": likes,
            "created_at": created_at,
        })

    save_json(reviews, "reviews.json")
    print_generation_summary("Reviews", len(reviews), "reviews.json")
    return reviews


if __name__ == "__main__":
    generate_reviews()
