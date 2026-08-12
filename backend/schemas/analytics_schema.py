"""Analytics API response schemas."""

from typing import Dict, Any, Optional
from pydantic import BaseModel


class DashboardSummarySchema(BaseModel):
    """BI Analytics Dashboard overview metrics."""

    total_users: int
    total_movies: int
    total_communities: int
    total_ratings: int
    total_reviews: int
    recommendations_today: int
    most_popular_movie: str
    most_popular_community: str
    average_rating: float
