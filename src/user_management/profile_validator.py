"""Profile validation engine enforcing username, age, and entity constraint rules."""

import re
from typing import Any, Dict, Optional, Set
from src.user_management.profile_utils import (
    DuplicateUserError,
    InvalidAgeError,
    InvalidUsernameError,
    logger,
)


class ProfileValidator:
    """Provides validation routines for user profiles and account data."""

    @staticmethod
    def validate_username(
        username: str, existing_usernames: Optional[Set[str]] = None
    ) -> bool:
        """Validates username formatting and uniqueness.

        Rules:
        - 3 to 30 characters in length.
        - Alphanumeric characters and underscores only (no spaces or special chars).
        - Unique among existing usernames if provided.

        Raises:
            InvalidUsernameError, DuplicateUserError.
        """
        if not username or not isinstance(username, str):
            raise InvalidUsernameError("Username cannot be empty or non-string.")

        clean_username = username.strip()
        if not (3 <= len(clean_username) <= 30):
            raise InvalidUsernameError(
                f"Invalid username length '{len(clean_username)}'. Must be between 3 and 30 characters."
            )

        if " " in clean_username:
            raise InvalidUsernameError("Username cannot contain spaces.")

        if not re.match(r"^[a-zA-Z0-9_]+$", clean_username):
            raise InvalidUsernameError(
                "Username can only contain alphanumeric characters and underscores."
            )

        if existing_usernames and clean_username.lower() in {u.lower() for u in existing_usernames}:
            raise DuplicateUserError(f"Username '{clean_username}' is already taken.")

        return True

    @staticmethod
    def validate_age(age: int) -> bool:
        """Validates user age constraints (13 to 100).

        Raises:
            InvalidAgeError.
        """
        if not isinstance(age, (int, float)) or not (13 <= age <= 100):
            raise InvalidAgeError(f"Invalid age '{age}'. User age must be between 13 and 100.")
        return True

    @staticmethod
    def validate_profile_data(
        data: Dict[str, Any], existing_usernames: Optional[Set[str]] = None
    ) -> None:
        """Validates a complete user dictionary payload before profile creation or update."""
        if "username" in data:
            ProfileValidator.validate_username(data["username"], existing_usernames)

        if "age" in data:
            ProfileValidator.validate_age(data["age"])

        logger.info("ProfileValidator: Profile data validated successfully.")
