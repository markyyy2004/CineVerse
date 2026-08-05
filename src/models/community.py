"""Community entity model definition."""

from dataclasses import dataclass
from typing import Optional, Dict, Any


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
    """

    community_id: str
    name: str
    description: str
    creator_id: str
    topic_genre_id: Optional[str] = None
    member_count: int = 1
    created_date: str = ""

    def to_dict(self) -> Dict[str, Any]:
        """Converts community instance to dictionary."""
        return {
            "community_id": self.community_id,
            "name": self.name,
            "description": self.description,
            "creator_id": self.creator_id,
            "topic_genre_id": self.topic_genre_id,
            "member_count": self.member_count,
            "created_date": self.created_date,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Community":
        """Creates a Community instance from dictionary."""
        return cls(
            community_id=data["community_id"],
            name=data["name"],
            description=data["description"],
            creator_id=data["creator_id"],
            topic_genre_id=data.get("topic_genre_id"),
            member_count=data.get("member_count", 1),
            created_date=data.get("created_date", ""),
        )
