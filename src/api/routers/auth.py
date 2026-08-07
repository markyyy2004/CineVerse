"""Authentication router for login, registration, and user session management."""

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from src.api.services.auth_service import AuthService
from src.api.schemas.user_schema import UserRegisterSchema, UserLoginSchema
from src.api.schemas.common_schema import success_response
from src.api.dependencies import get_current_user

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/register", summary="Register a new user account")
def register(payload: UserRegisterSchema):
    """Registers a new platform user."""
    auth_service = AuthService()
    user = auth_service.register_user(payload)
    return success_response(data=user, message="User registered successfully")


@router.post("/login", summary="OAuth2 Login to obtain JWT tokens")
def login(payload: UserLoginSchema):
    """Authenticates user and returns access & refresh tokens."""
    auth_service = AuthService()
    tokens = auth_service.login_user(payload)
    user = auth_service.user_repo.get_by_username(payload.username)
    if user and "password" in user:
        user = {k: v for k, v in user.items() if k != "password"}
    tokens["user"] = user
    return success_response(data=tokens, message="Login successful")


@router.get("/me", summary="Get authenticated user profile")
def get_me(current_user: dict = Depends(get_current_user)):
    """Returns profile data of currently authenticated user."""
    return success_response(data=current_user, message="Current user profile retrieved")
