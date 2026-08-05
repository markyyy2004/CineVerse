"""Generator script for Reviews dataset.

Generates:
- reviews.json (50,000 records)
"""

import json
import random
import sys
from datetime import datetime, timedelta
from pathlib import Path
from typing import Any, Dict, List, Tuple

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

from config.dataset_config import (
    NUM_MOVIES,
    NUM_REVIEWS,
    NUM_USERS,
    RANDOM_SEED,
    RAW_DATA_DIR,
)

POSITIVE_OPENINGS = [
    "An absolute masterpiece of modern cinema.", "This film completely blew away all my expectations.",
    "A breathtaking cinematic achievement that demands to be seen on the big screen.",
    "Stunning visual storytelling coupled with unforgettable performances.",
    "Truly an emotional rollercoaster from start to finish."
]

NEUTRAL_OPENINGS = [
    "A solid entry with impressive moments, though it stumbles occasionally.",
    "Decent watch overall, but it doesn't quite live up to the surrounding hype.",
    "Compelling premise and strong visuals, but the pacing drags in the middle act.",
    "An interesting experiment that works in some areas while falling flat in others."
]

NEGATIVE_OPENINGS = [
    "A disappointing misfire that fails to deliver on its intriguing premise.",
    "Heavy-handed direction and weak dialogue drag this film down significantly.",
    "Uninspiring performances and predictable plot twists make this hard to recommend.",
    "Visually stylish but utterly lacking in narrative depth or emotional resonance."
]

BODY_SENTENCES = [
    "The cinematography is sharp, using natural lighting and creative camera angles to establish mood.",
    "The lead actor delivers a nuanced performance that grounds the entire narrative.",
    "The sound design and musical score elevate the tension in critical scenes.",
    "Character development feels genuine, allowing the audience to invest in their personal journeys.",
    "Special effects are seamlessly integrated without overpowering the underlying story.",
    "Dialogue is witty and sharp, giving each scene a distinct rhythmic energy.",
    "The direction is steady and confident, weaving multiple storylines with skill.",
    "Editing maintains a steady momentum that keeps viewers engaged throughout.",
    "Supporting cast members provide strong performances that add depth to the world-building.",
    "Themes of redemption, identity, and sacrifice are explored with emotional clarity."
]

CLOSINGS = [
    "I would highly recommend this to anyone who loves deep, immersive storytelling.",
    "Definitely worth a watch if you are a fan of the genre.",
    "A memorable film experience that will stay with you long after the credits roll.",
    "Worth checking out on a weekend, even if it is not groundbreaking.",
    "Ultimately, it leaves much to be desired, but die-hard fans might find something to enjoy."
]


def generate_review_text(rating: float) -> str:
    """Generates realistic review text (15-300 words) based on sentiment/rating."""
    if rating >= 4.0:
        opening = random.choice(POSITIVE_OPENINGS)
    elif rating >= 2.5:
        opening = random.choice(NEUTRAL_OPENINGS)
    else:
        opening = random.choice(NEGATIVE_OPENINGS)

    num_body_sentences = random.randint(2, 6)
    body = " ".join(random.sample(BODY_SENTENCES, num_body_sentences))
    closing = random.choice(CLOSINGS)

    full_text = f"{opening} {body} {closing}"
    return full_text


def generate_random_review_date() -> str:
    """Generates random review date between 2018-01-01 and 2026-02-15."""
    start = datetime(2018, 1, 1)
    end = datetime(2026, 2, 15)
    delta = end - start
    random_days = random.randint(0, delta.days)
    res_date = start + timedelta(days=random_days)
    return res_date.strftime("%Y-%m-%d")


def generate_reviews() -> List[Dict[str, Any]]:
    """Generates synthetic movie reviews dataset."""
    random.seed(RANDOM_SEED)

    ratings_path = RAW_DATA_DIR / "ratings.json"
    rating_pool: List[Tuple[int, int, float]] = []

    if ratings_path.exists():
        with open(ratings_path, "r", encoding="utf-8") as f:
            ratings_data = json.load(f)
        for r in ratings_data:
            rating_pool.append((r["user_id"], r["movie_id"], r["rating"]))

    reviews = []
    used_pairs = set()

    for i in range(1, NUM_REVIEWS + 1):
        if rating_pool and len(used_pairs) < len(rating_pool):
            u_id, m_id, rating_val = rating_pool[(i - 1) % len(rating_pool)]
            if (u_id, m_id) in used_pairs:
                u_id = random.randint(1, NUM_USERS)
                m_id = random.randint(1, NUM_MOVIES)
                rating_val = round(random.uniform(1.0, 5.0), 1)
        else:
            u_id = random.randint(1, NUM_USERS)
            m_id = random.randint(1, NUM_MOVIES)
            rating_val = round(random.uniform(1.0, 5.0), 1)

        used_pairs.add((u_id, m_id))
        review_text = generate_review_text(rating_val)
        likes = random.randint(0, 500)
        created_at = generate_random_review_date()

        reviews.append({
            "id": i,
            "user_id": u_id,
            "movie_id": m_id,
            "rating": int(round(rating_val)) if rating_val.is_integer() else rating_val,
            "review": review_text,
            "likes": likes,
            "created_at": created_at
        })

    RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)
    filepath = RAW_DATA_DIR / "reviews.json"
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(reviews, f, indent=2, ensure_ascii=False)

    print(f"Generating Reviews...\n[====================] 100%\n{len(reviews)} Reviews Generated\nSaved to {filepath.relative_to(BASE_DIR)}\n")
    return reviews


if __name__ == "__main__":
    generate_reviews()
