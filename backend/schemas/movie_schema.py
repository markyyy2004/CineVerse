"""Movie request and response Pydantic schemas."""

from typing import List, Optional
from pydantic import BaseModel


class MovieCreateSchema(BaseModel):
    """Payload for adding a new movie to catalog by administrator."""

    title: str
    original_title: Optional[str] = None
    synopsis: Optional[str] = None
    overview: Optional[str] = None
    release_year: Optional[int] = 2024
    release_date: Optional[str] = None
    duration_minutes: Optional[int] = 120
    runtime: Optional[int] = None
    poster_url: Optional[str] = None
    backdrop_url: Optional[str] = None
    director: Optional[str] = None
    director_id: Optional[str] = None
    studio_id: Optional[str] = None
    country_id: Optional[str] = None
    language_id: Optional[str] = None
    genres: Optional[List[str]] = []
    actors: Optional[List[str]] = []
    genre_ids: Optional[List[str]] = []
    actor_ids: Optional[List[str]] = []
    imdb_rating: Optional[float] = 0.0
    imdb_vote_count: Optional[int] = 0
    imdb_url: Optional[str] = None
    youtube_trailer_url: Optional[str] = None
    popularity: Optional[float] = 0.0
    featured: Optional[bool] = False
    trending: Optional[bool] = False


class MovieUpdateSchema(BaseModel):
    """Payload for updating movie details by administrator."""

    title: Optional[str] = None
    original_title: Optional[str] = None
    synopsis: Optional[str] = None
    overview: Optional[str] = None
    release_year: Optional[int] = None
    release_date: Optional[str] = None
    duration_minutes: Optional[int] = None
    runtime: Optional[int] = None
    poster_url: Optional[str] = None
    backdrop_url: Optional[str] = None
    director: Optional[str] = None
    director_id: Optional[str] = None
    studio_id: Optional[str] = None
    country_id: Optional[str] = None
    language_id: Optional[str] = None
    genres: Optional[List[str]] = None
    actors: Optional[List[str]] = None
    genre_ids: Optional[List[str]] = None
    actor_ids: Optional[List[str]] = None
    imdb_rating: Optional[float] = None
    imdb_vote_count: Optional[int] = None
    imdb_url: Optional[str] = None
    youtube_trailer_url: Optional[str] = None
    popularity: Optional[float] = None
    featured: Optional[bool] = None
    trending: Optional[bool] = None
    is_active: Optional[bool] = None


class MovieResponseSchema(BaseModel):
    """Movie catalog response schema."""

    id: str
    title: str
    release_year: int
    duration_minutes: int
    synopsis: str
    director_id: Optional[str] = None
    studio_id: Optional[str] = None
    country_id: Optional[str] = None
    language_id: Optional[str] = None
    average_rating: float = 0.0
    vote_count: int = 0

