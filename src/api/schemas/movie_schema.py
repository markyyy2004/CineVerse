"""Movie request and response Pydantic schemas."""

from typing import List, Optional
from pydantic import BaseModel


class MovieCreateSchema(BaseModel):
    """Payload for adding a new movie to catalog."""

    title: str
    release_year: int
    duration_minutes: int
    synopsis: str
    director_id: Optional[str] = None
    studio_id: Optional[str] = None
    country_id: Optional[str] = None
    language_id: Optional[str] = None
    genre_ids: List[str] = []
    actor_ids: List[str] = []


class MovieUpdateSchema(BaseModel):
    """Payload for updating movie details."""

    title: Optional[str] = None
    release_year: Optional[int] = None
    duration_minutes: Optional[int] = None
    synopsis: Optional[str] = None
    average_rating: Optional[float] = None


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
