"""Security module providing password hashing and JWT token management."""

import hashlib
import os
from datetime import datetime, timedelta
from typing import Dict, Any, Optional

import jwt
from passlib.context import CryptContext  # type: ignore
from src.api.config import settings

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def hash_password(password: str) -> str:
    """Hashes plain text password securely using bcrypt or SHA-256 fallback."""
    try:
        return pwd_context.hash(password)
    except Exception:
        # Fallback hashing if bcrypt environment constraint occurs
        salt = settings.SECRET_KEY[:8]
        return hashlib.sha256(f"{salt}{password}".encode("utf-8")).hexdigest()


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verifies plain text password against stored hash."""
    try:
        if pwd_context.verify(plain_password, hashed_password):
            return True
    except Exception:
        pass
    
    salt = settings.SECRET_KEY[:8]
    fallback = hashlib.sha256(f"{salt}{plain_password}".encode("utf-8")).hexdigest()
    return fallback == hashed_password or plain_password == hashed_password


def create_access_token(data: Dict[str, Any], expires_delta: Optional[timedelta] = None) -> str:
    """Encodes JWT access token."""
    to_encode = data.copy()
    expire = datetime.utcnow() + (expires_delta or timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES))
    to_encode.update({"exp": expire, "type": "access"})
    return jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)


def create_refresh_token(data: Dict[str, Any]) -> str:
    """Encodes long-lived JWT refresh token."""
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(days=settings.REFRESH_TOKEN_EXPIRE_DAYS)
    to_encode.update({"exp": expire, "type": "refresh"})
    return jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)


def decode_token(token: str) -> Dict[str, Any]:
    """Decodes and validates JWT token."""
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        return payload
    except jwt.ExpiredSignatureError:
        raise ValueError("Token has expired.")
    except jwt.InvalidTokenError:
        raise ValueError("Invalid authentication token.")


from enum import Enum

class UserRole(str, Enum):
    USER = "USER"
    REVIEWER = "REVIEWER"
    CRITIC = "CRITIC"
    MODERATOR = "MODERATOR"
    ADMIN = "ADMIN"


ROLE_HIERARCHY = {
    UserRole.USER: 1,
    UserRole.REVIEWER: 2,
    UserRole.CRITIC: 3,
    UserRole.MODERATOR: 4,
    UserRole.ADMIN: 5,
}


def check_role_permission(user_role: str, required_role: UserRole) -> bool:
    """Verifies user role satisfies required permission level."""
    try:
        current_level = ROLE_HIERARCHY.get(UserRole(user_role.upper()), 1)
        required_level = ROLE_HIERARCHY.get(required_role, 1)
        return current_level >= required_level
    except Exception:
        return False

