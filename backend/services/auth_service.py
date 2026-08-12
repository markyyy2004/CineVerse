"""Authentication service handling registration, login, and security tokens."""

import uuid
from typing import Dict, Any, Optional
from fastapi import HTTPException, status

from src.database.repository import UserRepository
from src.database.database_manager import default_db_manager
from src.api.security import hash_password
from src.api.authentication import AuthenticationManager
from src.api.schemas.user_schema import UserRegisterSchema, UserLoginSchema


class AuthService:
    """Business logic service for user authentication and account management."""

    def __init__(self, user_repository: Optional[UserRepository] = None):
        self.user_repo = user_repository or UserRepository()
        self.auth_manager = AuthenticationManager(self.user_repo)

    def register_user(self, payload: UserRegisterSchema) -> Dict[str, Any]:
        """Registers a new user account."""
        existing = self.user_repo.get_by_username(payload.username)
        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Username '{payload.username}' is already registered.",
            )

        new_id = str(uuid.uuid4())[:8]
        
        # Verify FK lookups or set to None if missing in DB
        db = self.user_repo.db
        country_res = db.fetch_one("SELECT id FROM countries WHERE id = ?;", (payload.country,)) if payload.country else None
        country_id = payload.country if country_res else None

        lang_res = db.fetch_one("SELECT id FROM languages WHERE id = ?;", (payload.language,)) if payload.language else None
        language_id = payload.language if lang_res else None

        user_dict = {
            "id": new_id,
            "username": payload.username,
            "full_name": payload.full_name,
            "email": payload.email or f"{payload.username}@example.com",
            "password": hash_password(payload.password),
            "age": payload.age,
            "bio": payload.bio,
            "country_id": country_id,
            "language_id": language_id,
            "activity_level": "New User",
            "social_score": 10,
            "role": "USER",
            "is_active": 1,
            "join_date": "2026-08-07",
        }
        self.user_repo.create(user_dict)
        return user_dict


    def login_user(self, payload: UserLoginSchema) -> Dict[str, Any]:
        """Authenticates user login and returns access & refresh tokens."""
        user = self.auth_manager.authenticate_user(payload.username, payload.password)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid username or password.",
            )

        return self.auth_manager.generate_tokens_for_user(user)
