"""Genres API router."""

from fastapi import APIRouter, Query, HTTPException, status
from src.database.repository import GenreRepository
from src.api.schemas.common_schema import success_response

router = APIRouter(prefix="/genres", tags=["Genres"])


@router.get("", summary="List genres")
def list_genres():
    """Retrieves all movie genres."""
    repo = GenreRepository()
    genres = repo.get_all(limit=100)
    return success_response(data=genres, message="Genres retrieved")


@router.get("/{genre_id}", summary="Get genre details")
def get_genre_by_id(genre_id: str):
    """Retrieves genre details by ID."""
    repo = GenreRepository()
    genre = repo.get_by_id(genre_id)
    if not genre:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Genre not found.")
    return success_response(data=genre, message="Genre details retrieved")
