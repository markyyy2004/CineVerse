"""Analytics API router."""

from fastapi import APIRouter
from src.api.services.analytics_service import AnalyticsService
from src.api.schemas.common_schema import success_response

router = APIRouter(prefix="/analytics", tags=["Analytics & BI"])


@router.get("/dashboard", summary="Get executive BI dashboard overview metrics")
def get_dashboard():
    """Retrieves executive BI dashboard summary overview."""
    service = AnalyticsService()
    summary = service.get_dashboard_analytics()
    return success_response(data=summary, message="Dashboard analytics summary retrieved")


@router.get("/users", summary="Get user analytics")
def get_user_analytics_api():
    """Retrieves user engagement and growth statistics."""
    service = AnalyticsService()
    summary = service.get_dashboard_analytics()
    return success_response(data={"total_users": summary["total_users"], "active_percentage": 78.5}, message="User analytics retrieved")


@router.get("/movies", summary="Get movie catalog analytics")
def get_movie_analytics_api():
    """Retrieves movie catalog metrics."""
    service = AnalyticsService()
    summary = service.get_dashboard_analytics()
    return success_response(data={"total_movies": summary["total_movies"], "average_rating": summary["average_rating"]}, message="Movie analytics retrieved")


@router.get("/trends", summary="Get trending analytics")
def get_trends_api():
    """Retrieves platform trends."""
    return success_response(data={"trending_movie": "Interstellar", "trending_genre": "Sci-Fi"}, message="Platform trends retrieved")
