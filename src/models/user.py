"""Strongly-typed User domain model for CineVerse."""

from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Union


@dataclass
class User:
    """Represents a CineVerse platform user entity.

    Attributes:
        id: Unique identifier for the user (integer or string).
        username: Unique user handle.
        full_name: Display name of the user.
        age: User age in years (13-100).
        bio: Personal user biography string.
        country: Country name or ID.
        language: Preferred language.
        email: Contact email address.
        join_date: ISO registration date string.
        watched_movies: List of watched movie IDs.
        watchlist: List of unwatched movie IDs on watchlist.
        favorite_movies: List of top favorite movie IDs.
        favorite_genres: List of favorite genre IDs or names.
        favorite_actors: List of favorite actor IDs.
        favorite_directors: List of favorite director IDs.
        friends: List of friend user IDs.
        joined_communities: List of joined community IDs.
        ratings: List of rating dictionaries or objects.
        reviews: List of review dictionaries or objects.
        activity_level: Derived activity tier label.
        social_score: Calculated social engagement score.
    """

    id: Union[int, str] = 1
    username: str = "user"
    full_name: str = "User"
    age: int = 25
    bio: str = "Movie enthusiast and CineVerse member."
    country: Union[str, int] = "USA"
    language: Union[str, int] = "English"
    email: str = ""
    join_date: str = "2026-01-01"
    favorite_genres: List[Any] = field(default_factory=list)
    favorite_actors: List[Any] = field(default_factory=list)
    favorite_directors: List[Any] = field(default_factory=list)
    joined_communities: List[Any] = field(default_factory=list)
    watched_movies: List[Any] = field(default_factory=list)
    watchlist: List[Any] = field(default_factory=list)
    favorite_movies: List[Any] = field(default_factory=list)
    friends: List[Any] = field(default_factory=list)
    ratings: List[Dict[str, Any]] = field(default_factory=list)
    reviews: List[Dict[str, Any]] = field(default_factory=list)
    activity_level: str = "New User"
    social_score: int = 0
    role: str = "USER"
    is_active: bool = True
    user_id: Optional[Union[int, str]] = None

    def __post_init__(self) -> None:
        """Handles user_id alias argument if passed instead of id."""
        if self.user_id is not None and self.id == 1:
            self.id = self.user_id
        elif self.user_id is None:
            self.user_id = str(self.id)

    def to_dict(self) -> Dict[str, Any]:
        """Converts user instance to dictionary representation."""
        return {
            "id": self.id,
            "user_id": str(self.id),
            "username": self.username,
            "full_name": self.full_name,
            "age": self.age,
            "bio": self.bio,
            "country": self.country,
            "language": self.language,
            "email": self.email,
            "role": self.role,
            "is_active": self.is_active,
            "join_date": self.join_date,
            "watched_movies": self.watched_movies,
            "watchlist": self.watchlist,
            "favorite_movies": self.favorite_movies,
            "favorite_genres": self.favorite_genres,
            "favorite_actors": self.favorite_actors,
            "favorite_directors": self.favorite_directors,
            "friends": self.friends,
            "joined_communities": self.joined_communities,
            "ratings": self.ratings,
            "reviews": self.reviews,
            "activity_level": self.activity_level,
            "social_score": self.social_score,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "User":
        """Factory method deserializing a User instance from a dictionary."""
        u_id = data.get("id", data.get("user_id", 1))
        return cls(
            id=u_id,
            username=data.get("username", f"user_{u_id}"),
            full_name=data.get("full_name", f"User {u_id}"),
            age=data.get("age", 25),
            bio=data.get("bio", "Movie enthusiast and CineVerse member."),
            country=data.get("country", data.get("country_id", "USA")),
            language=data.get("language", data.get("language_id", "English")),
            email=data.get("email", f"{data.get('username', 'user')}@example.com"),
            role=data.get("role", "USER"),
            is_active=bool(data.get("is_active", True)),
            join_date=data.get("join_date", data.get("join_date", "2026-01-01")),
            watched_movies=data.get("watched_movies", []),
            watchlist=data.get("watchlist", []),
            favorite_movies=data.get("favorite_movies", []),
            favorite_genres=data.get("favorite_genres", []),
            favorite_actors=data.get("favorite_actors", []),
            favorite_directors=data.get("favorite_directors", []),
            friends=data.get("friends", []),
            joined_communities=data.get("joined_communities", []),
            ratings=data.get("ratings", []),
            reviews=data.get("reviews", []),
            activity_level=data.get("activity_level", "New User"),
            social_score=data.get("social_score", 0),
        )

