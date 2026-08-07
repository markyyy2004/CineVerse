"""Recommendation schemas for friends, movies, and communities."""

from typing import List, Dict, Any, Optional
from pydantic import BaseModel


class RecommendationItemSchema(BaseModel):
    """Generic recommendation item schema."""

    id: str
    name_or_title: str
    score: float
    reason: str


class RecommendationListResponseSchema(BaseModel):
    """Recommendation list response schema."""

    user_id: str
    recommendations_count: int
    items: List[Dict[str, Any]]
