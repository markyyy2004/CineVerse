"""API schemas package export."""

from src.api.schemas.common_schema import (
    APIResponse,
    PaginationInfo,
    success_response,
    error_response,
)
from src.api.schemas.user_schema import (
    UserRegisterSchema,
    UserLoginSchema,
    TokenResponseSchema,
    UserResponseSchema,
    UserUpdateSchema,
)
from src.api.schemas.movie_schema import (
    MovieCreateSchema,
    MovieUpdateSchema,
    MovieResponseSchema,
)
from src.api.schemas.recommendation_schema import (
    RecommendationItemSchema,
    RecommendationListResponseSchema,
)
from src.api.schemas.analytics_schema import DashboardSummarySchema

__all__ = [
    "APIResponse",
    "PaginationInfo",
    "success_response",
    "error_response",
    "UserRegisterSchema",
    "UserLoginSchema",
    "TokenResponseSchema",
    "UserResponseSchema",
    "UserUpdateSchema",
    "MovieCreateSchema",
    "MovieUpdateSchema",
    "MovieResponseSchema",
    "RecommendationItemSchema",
    "RecommendationListResponseSchema",
    "DashboardSummarySchema",
]
