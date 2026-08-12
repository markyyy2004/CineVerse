"""Recommendation APIs router."""

from fastapi import APIRouter, Query
from src.api.services.recommendation_service import RecommendationService
from src.api.schemas.common_schema import success_response

router = APIRouter(prefix="/recommendations", tags=["Recommendations"])


@router.get("/friends/{user_id}", summary="Get friend recommendations for user")
def get_friend_recommendations(user_id: str, limit: int = Query(10, ge=1, le=50)):
    """Retrieves recommended people you may know."""
    service = RecommendationService()
    recs = service.get_friend_recommendations(user_id, limit=limit)
    return success_response(data=recs, message="Friend recommendations retrieved")


@router.get("/movies/{user_id}", summary="Get movie recommendations for user")
def get_movie_recommendations(user_id: str, limit: int = Query(10, ge=1, le=50)):
    """Retrieves personalized movie recommendations."""
    service = RecommendationService()
    recs = service.get_movie_recommendations(user_id, limit=limit)
    return success_response(data=recs, message="Movie recommendations retrieved")


@router.get("/{user_id}", summary="Get personalized user recommendations")
def get_user_recommendations(user_id: str, limit: int = Query(10, ge=1, le=50)):
    """Exposes production recommendation engine output for a specific user ID."""
    service = RecommendationService()
    recs = service.get_movie_recommendations(user_id, limit=limit)
    response_items = [
        {
            "movie_id": item["movie_id"],
            "score": item["score"],
            "reason": item["reason"],
            "model_version": "hybrid_v3",
        }
        for item in recs
    ]
    return {
        "user_id": user_id,
        "recommendations": response_items,
    }


@router.get("/social/{user_id}", summary="Get multi-entity social recommendations")
def get_social_recommendations(user_id: str, limit: int = Query(5, ge=1, le=20)):
    """Retrieves combined social recommendations (movies, users, communities)."""
    service = RecommendationService()
    movie_recs = service.get_movie_recommendations(user_id, limit=limit)
    user_recs = service.get_friend_recommendations(user_id, limit=limit)
    comm_recs = service.get_community_recommendations(user_id, limit=limit)
    return success_response(
        data={
            "user_id": user_id,
            "movies": movie_recs,
            "people": user_recs,
            "communities": comm_recs,
        },
        message="Multi-entity social recommendations retrieved",
    )
