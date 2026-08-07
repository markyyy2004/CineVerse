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


@router.get("/communities/{user_id}", summary="Get community recommendations for user")
def get_community_recommendations(user_id: str, limit: int = Query(10, ge=1, le=50)):
    """Retrieves recommended movie enthusiast groups."""
    service = RecommendationService()
    recs = service.get_community_recommendations(user_id, limit=limit)
    return success_response(data=recs, message="Community recommendations retrieved")
