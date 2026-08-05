"""Dataset generation configuration parameters for CineVerse."""

from pathlib import Path

# Base Paths
BASE_DIR: Path = Path(__file__).resolve().parent.parent
DATA_DIR: Path = BASE_DIR / "data"
RAW_DATA_DIR: Path = DATA_DIR / "raw"

# Fixed Random Seed for Reproducibility
RANDOM_SEED: int = 42

# Production Dataset Target Sizes
NUM_USERS: int = 5000
NUM_MOVIES: int = 10000
NUM_ACTORS: int = 2000
NUM_DIRECTORS: int = 800
NUM_COMMUNITIES: int = 500
NUM_REVIEWS: int = 50000
NUM_RATINGS: int = 100000
NUM_FRIENDSHIPS: int = 60000
NUM_WATCHLISTS: int = 20000

# Supporting Lookup Target Sizes
NUM_COUNTRIES: int = 80
NUM_LANGUAGES: int = 25
NUM_STUDIOS: int = 300
NUM_STREAMING_PLATFORMS: int = 15
NUM_AWARDS: int = 100
NUM_GENRES: int = 30
