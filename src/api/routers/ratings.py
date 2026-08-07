"""Rating APIs router."""

import uuid
from typing import Optional
from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel, Field
from src.database.repository import RatingRepository
from src.api.schemas.common_schema import success_response

router = APIRouter(prefix="/ratings", tags=["Ratings"])


class RatingCreateSchema(BaseModel):
    user_id: str
    movie_id: str
    score: float = Field(..., ge=1.0, le=5.0)


@router.post("", summary="Log a movie rating")
def create_rating(payload: RatingCreateSchema):
    """Logs user star rating for a movie."""
    repo = RatingRepository()
    new_id = str(uuid.uuid4())[:8]
    rating_dict = {
        "id": new_id,
        "user_id": payload.user_id,
        "movie_id": payload.movie_id,
        "score": payload.score,
        "timestamp": "2026-08-07",
    }
    repo.create(rating_dict)
    return success_response(data=rating_dict, message="Movie rating logged successfully")


@router.get("/movie/{movie_id}", summary="Get ratings for a movie")
def get_movie_ratings(movie_id: str):
    """Retrieves ratings logged for specified movie."""
    repo = RatingRepository()
    ratings = repo.find_by({"movie_id": movie_id})
    return success_response(data=ratings, message="Movie ratings retrieved")


@router.delete("/{rating_id}", summary="Delete a rating entry")
def delete_rating(rating_id: str):
    """Deletes a rating log entry."""
    repo = RatingRepository()
    if not repo.exists(rating_id):
        raise HTTPException(status_code=404, detail="Rating entry not found")
    repo.delete(rating_id)
    return success_response(data={"id": rating_id}, message="Rating entry deleted")
