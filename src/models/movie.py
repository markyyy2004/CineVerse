"""Movie entity model definition."""

from dataclasses import dataclass, field
from typing import List, Dict, Any


@dataclass
class Movie:
    """Represents a movie entity in CineVerse.

    Attributes:
        movie_id: Unique identifier for the movie.
        title: Title of the movie.
        release_year: Year of release.
        duration_minutes: Runtime duration in minutes.
        synopsis: Plot overview summary.
        director_id: ID of the director.
        actor_ids: List of actor IDs starring in the movie.
        genre_ids: List of genre IDs associated with the movie.
        studio_id: ID of the producing studio.
        streaming_platform_ids: List of streaming platform IDs.
        country_id: Country of production ID.
        language_id: Primary spoken language ID.
        average_rating: Current mean user rating (1.0 - 5.0).
        vote_count: Total count of user ratings.
    """

    movie_id: str
    title: str
    release_year: int
    duration_minutes: int
    synopsis: str
    director_id: str
    actor_ids: List[str] = field(default_factory=list)
    genre_ids: List[str] = field(default_factory=list)
    studio_id: str = ""
    streaming_platform_ids: List[str] = field(default_factory=list)
    country_id: str = ""
    language_id: str = ""
    average_rating: float = 0.0
    vote_count: int = 0

    def to_dict(self) -> Dict[str, Any]:
        """Converts movie instance to dictionary representation."""
        return {
            "movie_id": self.movie_id,
            "title": self.title,
            "release_year": self.release_year,
            "duration_minutes": self.duration_minutes,
            "synopsis": self.synopsis,
            "director_id": self.director_id,
            "actor_ids": self.actor_ids,
            "genre_ids": self.genre_ids,
            "studio_id": self.studio_id,
            "streaming_platform_ids": self.streaming_platform_ids,
            "country_id": self.country_id,
            "language_id": self.language_id,
            "average_rating": self.average_rating,
            "vote_count": self.vote_count,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Movie":
        """Creates a Movie instance from a dictionary."""
        return cls(
            movie_id=data["movie_id"],
            title=data["title"],
            release_year=data["release_year"],
            duration_minutes=data["duration_minutes"],
            synopsis=data["synopsis"],
            director_id=data["director_id"],
            actor_ids=data.get("actor_ids", []),
            genre_ids=data.get("genre_ids", []),
            studio_id=data.get("studio_id", ""),
            streaming_platform_ids=data.get("streaming_platform_ids", []),
            country_id=data.get("country_id", ""),
            language_id=data.get("language_id", ""),
            average_rating=float(data.get("average_rating", 0.0)),
            vote_count=int(data.get("vote_count", 0)),
        )
