"""Review entity model definition."""

from dataclasses import dataclass
from typing import Dict, Any


@dataclass
class Review:
    """Represents a written movie review by a user.

    Attributes:
        review_id: Unique identifier for the review.
        user_id: Foreign key to User.
        movie_id: Foreign key to Movie.
        review_text: Text body of the review.
        likes_count: Number of likes received on review.
        timestamp: ISO datetime string when published.
    """

    review_id: str
    user_id: str
    movie_id: str
    review_text: str
    likes_count: int = 0
    timestamp: str = ""

    def to_dict(self) -> Dict[str, Any]:
        """Converts review instance to dictionary."""
        return {
            "review_id": self.review_id,
            "user_id": self.user_id,
            "movie_id": self.movie_id,
            "review_text": self.review_text,
            "likes_count": self.likes_count,
            "timestamp": self.timestamp,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Review":
        """Creates a Review instance from dictionary."""
        return cls(
            review_id=data["review_id"],
            user_id=data["user_id"],
            movie_id=data["movie_id"],
            review_text=data["review_text"],
            likes_count=data.get("likes_count", 0),
            timestamp=data.get("timestamp", ""),
        )
