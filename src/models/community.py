"""Community entity model definition for CineVerse social platform."""

from dataclasses import dataclass, field
from typing import Optional, Dict, Any, List


@dataclass
class Community:
    """Represents a movie enthusiast community group.

    Attributes:
        community_id: Unique identifier for the community.
        name: Name of the community group.
        description: Description / mission statement of group.
        creator_id: ID of the creating user.
        topic_genre_id: Primary genre focus (optional).
        member_count: Total member count.
        created_date: ISO date string when community was created.
        category: Category label (e.g. Marvel, Sci-Fi, Nolan Universe).
        genres: List of associated genre IDs or names.
        favorite_movies: List of featured movie IDs.
        favorite_actors: List of featured actor IDs.
        favorite_directors: List of featured director IDs.
        rules: List of community rules guidelines strings.
        admins: List of admin user IDs.
        moderators: List of moderator user IDs.
        members: List of member user IDs.
    """

    community_id: str
    name: str
    description: str
    creator_id: str
    topic_genre_id: Optional[str] = None
    member_count: int = 1
    created_date: str = ""
    category: str = "General"
    genres: List[str] = field(default_factory=list)
    favorite_movies: List[str] = field(default_factory=list)
    favorite_actors: List[str] = field(default_factory=list)
    favorite_directors: List[str] = field(default_factory=list)
    rules: List[str] = field(default_factory=list)
    admins: List[str] = field(default_factory=list)
    moderators: List[str] = field(default_factory=list)
    members: List[str] = field(default_factory=list)

    def __post_init__(self) -> None:
        """Ensures creator is in admins and members if empty."""
        if self.creator_id:
            c_str = str(self.creator_id)
            if c_str not in [str(a) for a in self.admins]:
                self.admins.append(c_str)
            if c_str not in [str(m) for m in self.members]:
                self.members.append(c_str)
        self.member_count = max(self.member_count, len(self.members))

    def to_dict(self) -> Dict[str, Any]:
        """Converts community instance to dictionary."""
        return {
            "community_id": str(self.community_id),
            "name": self.name,
            "description": self.description,
            "creator_id": str(self.creator_id),
            "topic_genre_id": self.topic_genre_id,
            "member_count": self.member_count,
            "created_date": self.created_date,
            "category": self.category,
            "genres": self.genres,
            "favorite_movies": self.favorite_movies,
            "favorite_actors": self.favorite_actors,
            "favorite_directors": self.favorite_directors,
            "rules": self.rules,
            "admins": self.admins,
            "moderators": self.moderators,
            "members": self.members,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Community":
        """Creates a Community instance from dictionary."""
        return cls(
            community_id=str(data["community_id"]),
            name=data["name"],
            description=data["description"],
            creator_id=str(data["creator_id"]),
            topic_genre_id=data.get("topic_genre_id"),
            member_count=int(data.get("member_count", 1)),
            created_date=data.get("created_date", ""),
            category=data.get("category", "General"),
            genres=data.get("genres", []),
            favorite_movies=data.get("favorite_movies", []),
            favorite_actors=data.get("favorite_actors", []),
            favorite_directors=data.get("favorite_directors", []),
            rules=data.get("rules", []),
            admins=data.get("admins", []),
            moderators=data.get("moderators", []),
            members=data.get("members", []),
        )
