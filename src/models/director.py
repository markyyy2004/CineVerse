"""Director entity model definition."""

from dataclasses import dataclass
from typing import Dict, Any


@dataclass
class Director:
    """Represents a movie director entity.

    Attributes:
        director_id: Unique identifier for the director.
        name: Full name of the director.
        birth_year: Year of birth.
        nationality: Country of origin.
        signature_style: Signature directing hallmark style.
    """

    director_id: str
    name: str
    birth_year: int
    nationality: str
    signature_style: str = ""

    def to_dict(self) -> Dict[str, Any]:
        """Converts director instance to dictionary."""
        return {
            "director_id": self.director_id,
            "name": self.name,
            "birth_year": self.birth_year,
            "nationality": self.nationality,
            "signature_style": self.signature_style,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Director":
        """Creates a Director instance from dictionary."""
        return cls(
            director_id=data["director_id"],
            name=data["name"],
            birth_year=data["birth_year"],
            nationality=data["nationality"],
            signature_style=data.get("signature_style", ""),
        )
