"""Role-based authorization checks for routes."""

from typing import Dict, Any, List
from fastapi import HTTPException, status


class Role:
    ADMIN = "admin"
    MODERATOR = "moderator"
    USER = "user"


def check_role_permission(user_role: str, allowed_roles: List[str]) -> bool:
    """Checks if user's role is included in allowed roles list."""
    if "admin" in allowed_roles and user_role == Role.ADMIN:
        return True
    return user_role in allowed_roles


def enforce_roles(current_user: Dict[str, Any], allowed_roles: List[str]) -> None:
    """Enforces role-based access control, raising 403 Forbidden if not permitted."""
    user_role = current_user.get("role", "user")
    if not check_role_permission(user_role, allowed_roles):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=f"User role '{user_role}' is not authorized to access this resource.",
        )
