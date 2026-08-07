"""Standardized API response schemas and helper builders."""

from datetime import datetime
from typing import Any, Dict, List, Optional, Generic, TypeVar
from pydantic import BaseModel, Field

T = TypeVar("T")


class PaginationInfo(BaseModel):
    """Pagination metadata model."""

    page: int = 1
    limit: int = 20
    total_items: int = 0
    total_pages: int = 0


class APIResponse(BaseModel, Generic[T]):
    """Standardized API envelope response structure."""

    success: bool = True
    message: str = "Operation completed successfully"
    data: Optional[Any] = None
    pagination: Optional[PaginationInfo] = None
    error: Optional[str] = None
    timestamp: str = Field(default_factory=lambda: datetime.now().isoformat())


def success_response(
    data: Any = None,
    message: str = "Success",
    page: Optional[int] = None,
    limit: Optional[int] = None,
    total_items: Optional[int] = None,
) -> Dict[str, Any]:
    """Builds a standardized success response dictionary."""
    pagination = None
    if page is not None and limit is not None and total_items is not None:
        total_pages = (total_items + limit - 1) // limit if limit > 0 else 1
        pagination = {
            "page": page,
            "limit": limit,
            "total_items": total_items,
            "total_pages": total_pages,
        }

    return {
        "success": True,
        "message": message,
        "data": data,
        "pagination": pagination,
        "error": None,
        "timestamp": datetime.now().isoformat(),
    }


def error_response(error_message: str, data: Any = None) -> Dict[str, Any]:
    """Builds a standardized error response dictionary."""
    return {
        "success": False,
        "message": "An error occurred",
        "data": data,
        "pagination": None,
        "error": error_message,
        "timestamp": datetime.now().isoformat(),
    }
