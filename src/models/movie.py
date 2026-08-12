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
    tmdb_id: str = ""
    original_title: str = ""
    poster_path: str = ""
    backdrop_path: str = ""
    popularity: float = 0.0
    original_language: str = ""
    tagline: str = ""
    youtube_video_id: str = ""
    youtube_trailer_url: str = ""
    poster_url: str = ""
    backdrop_url: str = ""
    imdb_rating: float = 0.0
    imdb_vote_count: int = 0
    imdb_url: str = ""
    featured: bool = False
    trending: bool = False
    is_active: bool = True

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
            "tmdb_id": self.tmdb_id,
            "original_title": self.original_title,
            "poster_path": self.poster_path,
            "backdrop_path": self.backdrop_path,
            "poster_url": self.poster_url,
            "backdrop_url": self.backdrop_url,
            "popularity": self.popularity,
            "original_language": self.original_language,
            "tagline": self.tagline,
            "youtube_video_id": self.youtube_video_id,
            "youtube_trailer_url": self.youtube_trailer_url,
            "imdb_rating": self.imdb_rating,
            "imdb_vote_count": self.imdb_vote_count,
            "imdb_url": self.imdb_url,
            "featured": self.featured,
            "trending": self.trending,
            "is_active": self.is_active,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Movie":
        """Creates a Movie instance from a dictionary."""
        return cls(
            movie_id=data.get("movie_id", data.get("id", "")),
            title=data["title"],
            release_year=data.get("release_year", 2024),
            duration_minutes=data.get("duration_minutes", 120),
            synopsis=data.get("synopsis", data.get("overview", "")),
            director_id=data.get("director_id", ""),
            actor_ids=data.get("actor_ids", []),
            genre_ids=data.get("genre_ids", []),
            studio_id=data.get("studio_id", ""),
            streaming_platform_ids=data.get("streaming_platform_ids", []),
            country_id=data.get("country_id", ""),
            language_id=data.get("language_id", ""),
            average_rating=float(data.get("average_rating", 0.0)),
            vote_count=int(data.get("vote_count", 0)),
            tmdb_id=str(data.get("tmdb_id", "") or ""),
            original_title=data.get("original_title", ""),
            poster_path=data.get("poster_path", ""),
            backdrop_path=data.get("backdrop_path", ""),
            poster_url=data.get("poster_url", ""),
            backdrop_url=data.get("backdrop_url", ""),
            popularity=float(data.get("popularity", 0.0)),
            original_language=data.get("original_language", ""),
            tagline=data.get("tagline", ""),
            youtube_video_id=data.get("youtube_video_id", ""),
            youtube_trailer_url=data.get("youtube_trailer_url", ""),
            imdb_rating=float(data.get("imdb_rating", 0.0)),
            imdb_vote_count=int(data.get("imdb_vote_count", 0)),
            imdb_url=data.get("imdb_url", ""),
            featured=bool(data.get("featured", False)),
            trending=bool(data.get("trending", False)),
            is_active=bool(data.get("is_active", True)),
        )


