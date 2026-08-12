"""Review APIs router."""

import uuid
from typing import Optional
from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel
from src.database.repository import ReviewRepository
from src.api.schemas.common_schema import success_response

router = APIRouter(prefix="/reviews", tags=["Reviews"])


class ReviewCreateSchema(BaseModel):
    user_id: str
    movie_id: str
    review_text: str


@router.post("", summary="Publish a written movie review")
def create_review(payload: ReviewCreateSchema):
    """Publishes a written review."""
    repo = ReviewRepository()
    new_id = str(uuid.uuid4())[:8]
    review_dict = {
        "id": new_id,
        "user_id": payload.user_id,
        "movie_id": payload.movie_id,
        "review_text": payload.review_text,
        "likes_count": 0,
        "timestamp": "2026-08-07",
    }
    repo.create(review_dict)
    return success_response(data=review_dict, message="Movie review published successfully")


@router.get("/movie/{movie_id}", summary="Get reviews for a movie")
def get_movie_reviews(movie_id: str):
    """Retrieves reviews written for specified movie."""
    repo = ReviewRepository()
    sql = """
        SELECT r.*, u.username as user_name, u.full_name, rat.score as rating
        FROM reviews r
        LEFT JOIN users u ON r.user_id = u.id
        LEFT JOIN ratings rat ON r.user_id = rat.user_id AND r.movie_id = rat.movie_id
        WHERE r.movie_id = ?
        LIMIT 20;
    """
    reviews = repo.db.fetch_all(sql, (movie_id,))
    if not reviews:
        reviews = repo.get_reviews_for_movie(movie_id)
    
    formatted = []
    for r in reviews:
        item = dict(r)
        item["user_name"] = item.get("full_name") or item.get("user_name") or "CineVerse Reviewer"
        item["user_avatar"] = "https://images.unsplash.com/photo-1534528741775-53994a69daeb?w=200&auto=format&fit=crop&q=80"
        item["rating"] = float(item.get("rating") or 4.5)
        formatted.append(item)
        
    return success_response(data=formatted, message="Movie reviews retrieved")


@router.get("/insights/{movie_id}", summary="Get NLP Review Intelligence & Aspect Insights")
def get_review_insights(movie_id: str):
    """Computes NLP sentiment analysis, topic extraction, and aspect insights for a movie."""
    from src.analytics.review_nlp import default_nlp_service
    repo = ReviewRepository()
    reviews = repo.get_reviews_for_movie(movie_id)
    insights = default_nlp_service.analyze_movie_reviews(reviews)
    return success_response(data=insights, message=f"Review NLP insights computed for movie '{movie_id}'")


@router.delete("/{review_id}", summary="Delete a review")
def delete_review(review_id: str):
    """Deletes a review."""
    repo = ReviewRepository()
    if not repo.exists(review_id):
        raise HTTPException(status_code=404, detail="Review not found")
    repo.delete(review_id)
    return success_response(data={"id": review_id}, message="Review deleted")
