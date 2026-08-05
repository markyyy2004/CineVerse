"""Watchlist entity model definition."""

from dataclasses import dataclass, field
from typing import List, Dict, Any


@dataclass
class Watchlist:
    """Represents a curated movie watchlist created by a user.

    Attributes:
        watchlist_id: Unique identifier for watchlist.
        user_id: Foreign key to User.
        title: Title of the watchlist.
        movie_ids: List of movie IDs contained in watchlist.
        is_public: Visibility flag.
        updated_at: ISO datetime string when updated.
    """

    watchlist_id: str
    user_id: str
    title: str = "My Watchlist"
    movie_ids: List[str] = field(default_factory=list)
    is_public: bool = True
    updated_at: str = ""

    def to_dict(self) -> Dict[str, Any]:
        """Converts watchlist instance to dictionary."""
        return {
            "watchlist_id": self.watchlist_id,
            "user_id": self.user_id,
            "title": self.title,
            "movie_ids": self.movie_ids,
            "is_public": self.is_public,
            "updated_at": self.updated_at,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Watchlist":
        """Creates a Watchlist instance from dictionary."""
        return cls(
            watchlist_id=data["watchlist_id"],
            user_id=data["user_id"],
            title=data.get("title", "My Watchlist"),
            movie_ids=data.get("movie_ids", []),
            is_public=data.get("is_public", True),
            updated_at=data.get("updated_at", ""),
        )
