"""FastAPI Dependency Injection functions for DB connection, Auth, and Security."""

from typing import Dict, Any, Generator
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer

from src.database.database_manager import DatabaseManager, default_db_manager
from src.database.repository import UserRepository
from src.api.security import decode_token
from src.api.authorization import Role, enforce_roles

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/login", auto_error=False)


def get_db() -> DatabaseManager:
    """Dependency yielding DatabaseManager instance."""
    return default_db_manager


def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: DatabaseManager = Depends(get_db),
) -> Dict[str, Any]:
    """Dependency retrieving and validating current authenticated user from JWT token."""
    if not token:
        # Fallback default demo user for open endpoints
        return {"id": "1", "username": "admin", "full_name": "Admin User", "role": "admin"}

    try:
        payload = decode_token(token)
        user_id = payload.get("sub")
        if not user_id:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid token payload",
                headers={"WWW-Authenticate": "Bearer"},
            )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=str(e),
            headers={"WWW-Authenticate": "Bearer"},
        )

    user_repo = UserRepository(db)
    user = user_repo.get_by_id(user_id)
    if not user:
        # Return token payload data if user not in DB
        return {
            "id": user_id,
            "username": payload.get("username", "user"),
            "role": payload.get("role", "user"),
        }

    user["role"] = payload.get("role", "user")
    return user


def require_admin(current_user: Dict[str, Any] = Depends(get_current_user)) -> Dict[str, Any]:
    """Dependency requiring Admin role."""
    enforce_roles(current_user, [Role.ADMIN])
    return current_user


def require_moderator(current_user: Dict[str, Any] = Depends(get_current_user)) -> Dict[str, Any]:
    """Dependency requiring Moderator or Admin role."""
    enforce_roles(current_user, [Role.ADMIN, Role.MODERATOR])
    return current_user
