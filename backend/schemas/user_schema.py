"""User request and response Pydantic schemas."""

from typing import List, Optional
from pydantic import BaseModel, EmailStr


class UserRegisterSchema(BaseModel):
    """Payload for user registration."""

    username: str
    password: str
    full_name: str
    email: Optional[str] = None
    age: Optional[int] = 25
    bio: Optional[str] = "Movie enthusiast and CineVerse member."
    country: Optional[str] = "USA"
    language: Optional[str] = "English"


class UserLoginSchema(BaseModel):
    """Payload for user authentication login."""

    username: str
    password: str


class TokenResponseSchema(BaseModel):
    """JWT Token response schema."""

    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    user_id: str
    username: str
    role: str = "user"


class UserUpdateSchema(BaseModel):
    """Payload for updating user profile."""

    full_name: Optional[str] = None
    bio: Optional[str] = None
    country: Optional[str] = None
    language: Optional[str] = None
    age: Optional[int] = None


class UserResponseSchema(BaseModel):
    """User response data model."""

    id: str
    username: str
    full_name: str
    age: int
    bio: str
    country: Optional[str] = None
    language: Optional[str] = None
    email: Optional[str] = None
    activity_level: str = "New User"
    social_score: int = 0
    join_date: Optional[str] = None
