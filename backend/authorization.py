"""Role-based authorization checks for routes."""

from typing import Dict, Any, List
from fastapi import HTTPException, status


class Role:
    ADMIN = "ADMIN"
    USER = "USER"


def check_role_permission(user_role: str, allowed_roles: List[str]) -> bool:
    """Checks if user's role is included in allowed roles list."""
    user_role_upper = (user_role or "USER").upper()
    allowed_upper = [r.upper() for r in allowed_roles]
    
    if Role.ADMIN in allowed_upper and user_role_upper == Role.ADMIN:
        return True
    return user_role_upper in allowed_upper


def enforce_roles(current_user: Dict[str, Any], allowed_roles: List[str]) -> None:
    """Enforces role-based access control, raising 403 Forbidden if not permitted."""
    user_role = current_user.get("role", Role.USER)
    if not check_role_permission(user_role, allowed_roles):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=f"Access forbidden: User role '{user_role}' is not authorized to access this resource.",
        )

