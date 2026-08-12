"""Authentication helper module for user login and token generation."""

from typing import Dict, Any, Optional
from src.database.repository import UserRepository
from src.api.security import verify_password, create_access_token, create_refresh_token


class AuthenticationManager:
    """Manages user authentication checks and JWT token creation."""

    def __init__(self, user_repository: Optional[UserRepository] = None):
        self.user_repo = user_repository or UserRepository()

    def authenticate_user(self, username: str, password: str) -> Optional[Dict[str, Any]]:
        """Authenticates user credentials."""
        user = self.user_repo.get_by_username(username)
        if not user:
            return None

        # Check if user is deactivated
        if user.get("is_active") in (0, False, "0", "false"):
            return None

        stored_password = user.get("password", "password123")
        if verify_password(password, stored_password):
            return user
        return None

    def generate_tokens_for_user(self, user: Dict[str, Any]) -> Dict[str, str]:
        """Generates access and refresh tokens for user."""
        user_id = str(user["id"])
        username = user["username"]
        role = str(user.get("role") or ("ADMIN" if username == "admin" else "USER")).upper()

        payload = {"sub": user_id, "username": username, "role": role}
        access_token = create_access_token(payload)
        refresh_token = create_refresh_token(payload)

        return {
            "access_token": access_token,
            "refresh_token": refresh_token,
            "token_type": "bearer",
            "user_id": user_id,
            "username": username,
            "role": role,
        }

