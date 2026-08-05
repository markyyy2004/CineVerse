"""Utility helper functions and data generators for CineVerse dataset engine."""

import json
import random
import sys
from datetime import datetime, timedelta
from pathlib import Path
from typing import Any, Dict, List

# Workspace Root
BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

from config.dataset_config import RAW_DATA_DIR, RANDOM_SEED


def save_json(data: List[Dict[str, Any]], filename: str) -> Path:
    """Ensures raw data directory exists and writes formatted JSON data.

    Args:
        data: List of dictionary records to write.
        filename: Target JSON filename.

    Returns:
        Path to the saved JSON file.
    """
    RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)
    filepath = RAW_DATA_DIR / filename
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    return filepath


def load_json(filename: str) -> List[Dict[str, Any]]:
    """Loads JSON data from the raw data directory.

    Args:
        filename: Name of the JSON file to read.

    Returns:
        List of dictionary records.

    Raises:
        FileNotFoundError: If the file does not exist.
    """
    filepath = RAW_DATA_DIR / filename
    if not filepath.exists():
        raise FileNotFoundError(f"Required raw dataset not found: {filepath}")
    with open(filepath, "r", encoding="utf-8") as f:
        return json.load(f)


def print_generation_summary(entity_name: str, count: int, filename: str) -> None:
    """Prints progress summary matching the standard CLI format.

    Args:
        entity_name: Name of the entity generated (e.g., 'Movies').
        count: Number of records generated.
        filename: Saved file name.
    """
    print(f"Generating {entity_name}...")
    print("[====================] 100%")
    print(f"{count} {entity_name} Generated")
    print(f"Saved to\ndata/raw/{filename}\n")


def random_date(start_year: int = 2018, end_year: int = 2026) -> str:
    """Generates a random ISO date string (YYYY-MM-DD) between start_year and end_year."""
    start_date = datetime(start_year, 1, 1)
    end_date = datetime(end_year, 2, 15)
    delta_days = (end_date - start_date).days
    random_days = random.randint(0, max(1, delta_days))
    res_date = start_date + timedelta(days=random_days)
    return res_date.strftime("%Y-%m-%d")


# Realistic Name Components
FIRST_NAMES = [
    "James", "Mary", "John", "Patricia", "Robert", "Jennifer", "Michael", "Linda",
    "William", "Elizabeth", "David", "Barbara", "Richard", "Susan", "Joseph", "Jessica",
    "Thomas", "Sarah", "Charles", "Karen", "Christopher", "Nancy", "Daniel", "Lisa",
    "Matthew", "Betty", "Anthony", "Margaret", "Donald", "Sandra", "Mark", "Ashley",
    "Paul", "Kimberly", "Steven", "Emily", "Andrew", "Donna", "Kenneth", "Michelle",
    "Joshua", "Carol", "Kevin", "Amanda", "Brian", "Dorothy", "George", "Melissa",
    "Edward", "Deborah", "Ronald", "Stephanie", "Timothy", "Rebecca", "Jason", "Sharon",
    "Jeffrey", "Laura", "Ryan", "Cynthia", "Jacob", "Kathleen", "Gary", "Amy",
    "Nicholas", "Shirley", "Eric", "Angela", "Jonathan", "Helen", "Stephen", "Anna",
    "Kenji", "Yuki", "Hiroshi", "Sakura", "Min-jun", "Seo-yun", "Wei", "Li",
    "Mateo", "Sofia", "Alejandro", "Isabella", "Lucas", "Camila", "Gabriel", "Valentina",
    "Jean", "Manon", "Pierre", "Camille", "Lukas", "Hannah", "Maximilian", "Emma",
    "Aarav", "Ananya", "Rohan", "Priya", "Vikram", "Kavya", "Tariq", "Fatima"
]

LAST_NAMES = [
    "Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis",
    "Rodriguez", "Martinez", "Hernandez", "Lopez", "Gonzalez", "Wilson", "Anderson", "Thomas",
    "Taylor", "Moore", "Jackson", "Martin", "Lee", "Perez", "Thompson", "White",
    "Harris", "Sanchez", "Clark", "Ramirez", "Lewis", "Robinson", "Walker", "Young",
    "Allen", "King", "Wright", "Scott", "Torres", "Nguyen", "Hill", "Flores",
    "Green", "Adams", "Nelson", "Baker", "Hall", "Rivera", "Campbell", "Mitchell",
    "Carter", "Roberts", "Gomez", "Phillips", "Evans", "Turner", "Diaz", "Parker",
    "Tanaka", "Sato", "Takahashi", "Kim", "Park", "Choi", "Zhang", "Wang", "Chen",
    "Dupont", "Bernard", "Müller", "Schmidt", "Sharma", "Verma", "Al-Mansoor", "El-Sayed"
]

MOVIE_PREFIXES = [
    "The Dark", "Eternal", "Shadow of", "Return to", "Chronicles of", "The Last",
    "Beyond the", "Whispers in", "The Lost", "Secrets of", "Echoes of", "Rise of",
    "Kingdom of", "Legend of", "The Silent", "Phantom", "Quantum", "Infinite",
    "Cosmic", "Vengeance of", "The Golden", "Forbidden", "Midnight", "The Crimson",
    "Agents of", "Fugitive from", "Escape to", "The Forgotten", "Guardians of", "Journey to"
]

MOVIE_NOUNS = [
    "Horizon", "Dawn", "Embers", "Labyrinth", "Odyssey", "Specter", "Reckoning",
    "Paradox", "Legacy", "Eclipse", "Sanctuary", "Vortex", "Cipher", "Empire",
    "Frontier", "Mirror", "Sentinel", "Apex", "Matrix", "Illusion", "Protocol",
    "Dynasty", "Requiem", "Mirage", "Prophecy", "Symphony", "Valhalla", "Nirvana"
]

REVIEW_POSITIVE = [
    "An absolute masterpiece of modern cinema. The direction, performances, and cinematography align flawlessly to deliver an unforgettable narrative experience.",
    "Breathtaking visuals combined with a compelling, emotionally resonant score. Highly recommended for fans of the genre.",
    "A thrilling ride from start to finish. The acting was stellar and the pacing kept me glued to the screen throughout.",
    "Phenomenal character development and incredible attention to detail. This film sets a new benchmark in storytelling.",
    "Brilliant storytelling with deep philosophical themes. A mesmerizing experience that demands multiple viewings.",
    "Exceptional direction and powerful lead performances. The climax leaves you in awe long after the credits roll."
]

REVIEW_NEUTRAL = [
    "A solid entry with impressive visual effects, though the middle act suffers from somewhat slow pacing.",
    "Decent performances across the board. The narrative holds attention, though it relies on familiar genre tropes.",
    "An entertaining film overall with good production values, though some character arcs feel underdeveloped.",
    "Visually stunning and well-acted, but the plot becomes slightly predictable toward the third act.",
    "A respectable effort that offers good moments of suspense, though it doesn't quite reach greatness."
]

REVIEW_NEGATIVE = [
    "Disappointing plot execution despite a promising premise. The dialogue feels forced and pacing is inconsistent.",
    "Fails to capture interest due to weak character motivations and convoluted narrative choices.",
    "Lacks emotional resonance and suffers from repetitive scenes. Could have been significantly better edited.",
    "Underwhelming performances and predictable plot twists make this a forgettable experience.",
    "Frustratingly disjointed narrative that struggles to maintain tension or deliver a satisfying resolution."
]
