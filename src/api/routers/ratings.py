"""Rating APIs router with upsert logic, movie rating recalculation, and DB persistence."""

import uuid
from datetime import datetime
from typing import Optional
from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel, Field
from src.database.repository import RatingRepository, MovieRepository
from src.api.schemas.common_schema import success_response
from src.utilities.redis_client import default_redis_client

router = APIRouter(prefix="/ratings", tags=["Ratings"])


class RatingCreateSchema(BaseModel):
    user_id: str
    movie_id: str
    score: float = Field(..., ge=1.0, le=5.0)


def _recalculate_movie_rating(movie_id: str):
    """Recalculates average_rating and vote_count for a movie from actual DB ratings."""
    repo = RatingRepository()
    movie_repo = MovieRepository()
    stats = repo.db.fetch_one(
        "SELECT AVG(score) as avg_score, COUNT(*) as vote_cnt FROM ratings WHERE movie_id = ?",
        (movie_id,)
    )
    if stats and stats.get("vote_cnt", 0) > 0:
        raw_avg = float(stats["avg_score"])
        # Map 1-5 star scale to 1-10 scale if needed or store average score directly (scaled to 10 for CineVerse)
        # Ratings in CineVerse are on 1-10 scale in UI (e.g. 5 stars = 10.0, 4 stars = 8.0)
        scale_avg = round(raw_avg * 2.0, 1)
        vote_cnt = int(stats["vote_cnt"])
        movie_repo.db.execute(
            "UPDATE movies SET average_rating = ?, vote_count = ? WHERE id = ?",
            (scale_avg, vote_cnt, movie_id)
        )
    else:
        movie_repo.db.execute(
            "UPDATE movies SET average_rating = 0.0, vote_count = 0 WHERE id = ?",
            (movie_id,)
        )
    
    # Invalidate cache
    default_redis_client.delete(f"movies:detail:{movie_id}")
    default_redis_client.clear()


@router.post("", summary="Log or update a movie rating")
def create_rating(payload: RatingCreateSchema):
    """Logs user star rating for a movie. Enforces one rating per user per movie."""
    repo = RatingRepository()
    timestamp_str = datetime.utcnow().strftime("%Y-%m-%d")

    existing = repo.get_user_rating_for_movie(payload.user_id, payload.movie_id)
    if existing:
        # Update existing rating
        rating_id = existing["id"]
        repo.db.execute(
            "UPDATE ratings SET score = ?, timestamp = ? WHERE id = ?",
            (payload.score, timestamp_str, rating_id)
        )
        rating_dict = {
            "id": rating_id,
            "user_id": payload.user_id,
            "movie_id": payload.movie_id,
            "score": payload.score,
            "timestamp": timestamp_str,
            "updated": True,
        }
    else:
        # Create new rating
        rating_id = str(uuid.uuid4())[:8]
        rating_dict = {
            "id": rating_id,
            "user_id": payload.user_id,
            "movie_id": payload.movie_id,
            "score": payload.score,
            "timestamp": timestamp_str,
            "updated": False,
        }
        repo.create(rating_dict)

    # Recalculate movie overall rating in DB
    _recalculate_movie_rating(payload.movie_id)

    return success_response(data=rating_dict, message="Movie rating recorded successfully")


@router.get("/user/{user_id}/movie/{movie_id}", summary="Get user rating for a specific movie")
def get_user_movie_rating(user_id: str, movie_id: str):
    """Retrieves existing rating for a specific user and movie pair."""
    repo = RatingRepository()
    rating = repo.get_user_rating_for_movie(user_id, movie_id)
    return success_response(data=rating, message="User rating retrieved")


@router.get("/movie/{movie_id}", summary="Get ratings for a movie")
def get_movie_ratings(movie_id: str):
    """Retrieves ratings logged for specified movie."""
    repo = RatingRepository()
    ratings = repo.find_by({"movie_id": movie_id})
    return success_response(data=ratings, message="Movie ratings retrieved")


@router.delete("/{rating_id}", summary="Delete a rating entry")
def delete_rating(rating_id: str):
    """Deletes a rating log entry and updates movie stats."""
    repo = RatingRepository()
    rating = repo.get_by_id(rating_id)
    if not rating:
        raise HTTPException(status_code=404, detail="Rating entry not found")
    movie_id = rating["movie_id"]
    repo.delete(rating_id)

    # Recalculate movie overall rating in DB
    _recalculate_movie_rating(movie_id)

    return success_response(data={"id": rating_id}, message="Rating entry deleted")
