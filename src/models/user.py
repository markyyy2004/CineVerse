"""User entity model definition."""

from dataclasses import dataclass, field
from typing import List, Dict, Any


@dataclass
class User:
    """Represents a CineVerse platform user.

    Attributes:
        user_id: Unique string identifier for the user.
        username: Unique handle.
        email: Email address.
        full_name: Display name of the user.
        join_date: ISO date string when user registered.
        favorite_genres: List of preferred genre IDs/names.
        favorite_actors: List of preferred actor IDs.
        favorite_directors: List of preferred director IDs.
        joined_communities: List of community IDs user is a member of.
    """

    user_id: str
    username: str
    email: str
    full_name: str
    join_date: str
    favorite_genres: List[str] = field(default_factory=list)
    favorite_actors: List[str] = field(default_factory=list)
    favorite_directors: List[str] = field(default_factory=list)
    joined_communities: List[str] = field(default_factory=list)

    def to_dict(self) -> Dict[str, Any]:
        """Converts user instance to dictionary representation."""
        return {
            "user_id": self.user_id,
            "username": self.username,
            "email": self.email,
            "full_name": self.full_name,
            "join_date": self.join_date,
            "favorite_genres": self.favorite_genres,
            "favorite_actors": self.favorite_actors,
            "favorite_directors": self.favorite_directors,
            "joined_communities": self.joined_communities,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "User":
        """Creates a User instance from a dictionary."""
        return cls(
            user_id=data["user_id"],
            username=data["username"],
            email=data["email"],
            full_name=data["full_name"],
            join_date=data["join_date"],
            favorite_genres=data.get("favorite_genres", []),
            favorite_actors=data.get("favorite_actors", []),
            favorite_directors=data.get("favorite_directors", []),
            joined_communities=data.get("joined_communities", []),
        )
