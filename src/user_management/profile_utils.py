"""Utility helper routines, exceptions, and logging configuration for User Profile Management."""

import logging
from pathlib import Path
from typing import Optional

from config.settings import settings
from src.utilities.logger import setup_logger

PROFILE_LOG_FILE: Path = settings.LOGS_DIR / "profile.log"


def get_profile_logger(
    name: str = "cineverse.user_management",
    log_file: Path = PROFILE_LOG_FILE,
) -> logging.Logger:
    """Configures and returns a dedicated logger for profile management operations.

    Args:
        name: Logger name.
        log_file: Target log file path. Defaults to logs/profile.log.

    Returns:
        logging.Logger instance.
    """
    return setup_logger(name=name, log_file=log_file)


logger = get_profile_logger()


class ProfileError(Exception):
    """Base exception class for profile management failures."""

    pass


class ProfileNotFoundError(ProfileError):
    """Raised when a requested user profile cannot be found."""

    pass


class InvalidUsernameError(ProfileError):
    """Raised when a username fails validation constraints."""

    pass


class InvalidAgeError(ProfileError):
    """Raised when a user age is invalid or out of allowed bounds."""

    pass


class DuplicateUserError(ProfileError):
    """Raised when attempting to create a profile with a duplicate username or ID."""

    pass
