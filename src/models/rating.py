"""Rating entity model definition."""

from dataclasses import dataclass
from typing import Dict, Any


@dataclass
class Rating:
    """Represents a movie star rating log by a user.

    Attributes:
        rating_id: Unique identifier for rating entry.
        user_id: Foreign key to User.
        movie_id: Foreign key to Movie.
        score: Rating score in scale 1.0 to 5.0.
        timestamp: ISO datetime string when logged.
    """

    rating_id: str
    user_id: str
    movie_id: str
    score: float
    timestamp: str = ""

    def to_dict(self) -> Dict[str, Any]:
        """Converts rating instance to dictionary."""
        return {
            "rating_id": self.rating_id,
            "user_id": self.user_id,
            "movie_id": self.movie_id,
            "score": self.score,
            "timestamp": self.timestamp,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Rating":
        """Creates a Rating instance from dictionary."""
        return cls(
            rating_id=data["rating_id"],
            user_id=data["user_id"],
            movie_id=data["movie_id"],
            score=float(data["score"]),
            timestamp=data.get("timestamp", ""),
        )
