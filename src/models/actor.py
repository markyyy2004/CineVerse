"""Actor entity model definition."""

from dataclasses import dataclass, field
from typing import List, Dict, Any


@dataclass
class Actor:
    """Represents an actor entity.

    Attributes:
        actor_id: Unique identifier for the actor.
        name: Full name of the actor.
        birth_year: Year of birth.
        nationality: Country of origin.
        known_for_movie_ids: Key filmography movie IDs.
    """

    actor_id: str
    name: str
    birth_year: int
    nationality: str
    known_for_movie_ids: List[str] = field(default_factory=list)

    def to_dict(self) -> Dict[str, Any]:
        """Converts actor instance to dictionary."""
        return {
            "actor_id": self.actor_id,
            "name": self.name,
            "birth_year": self.birth_year,
            "nationality": self.nationality,
            "known_for_movie_ids": self.known_for_movie_ids,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Actor":
        """Creates an Actor instance from dictionary."""
        return cls(
            actor_id=data["actor_id"],
            name=data["name"],
            birth_year=data["birth_year"],
            nationality=data["nationality"],
            known_for_movie_ids=data.get("known_for_movie_ids", []),
        )
