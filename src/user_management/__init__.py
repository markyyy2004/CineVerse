"""CineVerse User Profile Management System.

Provides User model management, profile CRUD operations, validation rules,
profile statistics calculations, CLI card formatting, and profile exporting routines.
"""

from src.user_management.profile_exporter import ProfileExporter
from src.user_management.profile_formatter import ProfileFormatter
from src.user_management.profile_manager import ProfileManager
from src.user_management.profile_service import ProfileService
from src.user_management.profile_statistics import ProfileStatistics
from src.user_management.profile_utils import (
    DuplicateUserError,
    InvalidAgeError,
    InvalidUsernameError,
    ProfileError,
    ProfileNotFoundError,
)
from src.user_management.profile_validator import ProfileValidator

__all__ = [
    "ProfileManager",
    "ProfileService",
    "ProfileValidator",
    "ProfileFormatter",
    "ProfileStatistics",
    "ProfileExporter",
    "ProfileError",
    "ProfileNotFoundError",
    "InvalidUsernameError",
    "InvalidAgeError",
    "DuplicateUserError",
]
