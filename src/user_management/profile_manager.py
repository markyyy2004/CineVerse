"""Profile Manager module providing CRUD operations and search indexing for User objects."""

from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Union

from config.settings import settings
from src.data_loader.loader import DataLoader
from src.models.user import User
from src.user_management.profile_statistics import ProfileStatistics
from src.user_management.profile_utils import (
    DuplicateUserError,
    ProfileNotFoundError,
    logger,
)
from src.user_management.profile_validator import ProfileValidator


class ProfileManager:
    """Manages User profile CRUD, indexing, persistence, and search queries."""

    def __init__(self, data_dir: Optional[Path] = None, auto_load: bool = True):
        """Initializes ProfileManager with an in-memory user registry.

        Args:
            data_dir: Path to directory containing users.json dataset.
            auto_load: If True, automatically populates registry using DataLoader.
        """
        self.data_dir = data_dir or settings.CLEANED_DATA_DIR
        self._users_by_id: Dict[Union[int, str], User] = {}
        self._users_by_username: Dict[str, User] = {}

        if auto_load:
            self._load_all_from_disk()
        logger.info(f"ProfileManager initialized with {len(self._users_by_id)} user profiles.")

    def _load_all_from_disk(self) -> None:
        """Populates in-memory registry from users.json via DataLoader."""
        loader = DataLoader(data_dir=self.data_dir, use_cache=True)
        try:
            raw_users = loader.load_users(validate=False)
            for rec in raw_users:
                user = User.from_dict(rec)
                self._index_user(user)
            logger.info(f"ProfileManager: Indexed {len(self._users_by_id)} user profiles from disk.")
        except Exception as e:
            logger.warning(f"ProfileManager: Could not load initial users dataset: {e}")

    def _index_user(self, user: User) -> None:
        """Indexes a user by both ID and lowercase username."""
        self._users_by_id[user.id] = user
        self._users_by_id[str(user.id)] = user
        self._users_by_username[user.username.lower()] = user

    def _unindex_user(self, user: User) -> None:
        """Removes indexes for a user."""
        self._users_by_id.pop(user.id, None)
        self._users_by_id.pop(str(user.id), None)
        self._users_by_username.pop(user.username.lower(), None)

    def get_existing_usernames(self) -> Set[str]:
        """Returns set of all registered lowercase usernames."""
        return set(self._users_by_username.keys())

    def create_profile(
        self,
        username: str,
        full_name: str,
        age: int = 25,
        bio: str = "Movie enthusiast and CineVerse member.",
        country: Union[str, int] = "USA",
        language: Union[str, int] = "English",
        user_id: Optional[Union[int, str]] = None,
        **kwargs: Any,
    ) -> User:
        """Creates and indexes a new User profile.

        Raises:
            DuplicateUserError, InvalidUsernameError, InvalidAgeError.
        """
        existing_usernames = self.get_existing_usernames()
        ProfileValidator.validate_username(username, existing_usernames)
        ProfileValidator.validate_age(age)

        if user_id is None:
            # Auto-generate next integer ID
            int_ids = [int(u_id) for u_id in self._users_by_id.keys() if str(u_id).isdigit()]
            user_id = max(int_ids) + 1 if int_ids else 1
        elif user_id in self._users_by_id or str(user_id) in self._users_by_id:
            raise DuplicateUserError(f"User ID '{user_id}' already exists.")

        user = User(
            id=user_id,
            username=username.strip(),
            full_name=full_name.strip(),
            age=age,
            bio=bio.strip(),
            country=country,
            language=language,
            **kwargs,
        )

        user.activity_level = ProfileStatistics.calculate_activity_level(user)
        user.social_score = ProfileStatistics.calculate_social_score(user)

        self._index_user(user)
        logger.info(f"ProfileManager: Created new profile for @{user.username} (ID: {user.id})")
        return user

    def load_profile(self, user_id_or_username: Union[int, str]) -> User:
        """Loads a User profile by ID or username handle.

        Raises:
            ProfileNotFoundError if not found.
        """
        user = self.get_user(user_id_or_username)
        if not user:
            raise ProfileNotFoundError(f"User profile '{user_id_or_username}' not found.")
        return user

    def get_user(self, user_id_or_username: Union[int, str]) -> Optional[User]:
        """Retrieves a User object by ID or username if present, else None."""
        if user_id_or_username in self._users_by_id:
            return self._users_by_id[user_id_or_username]

        str_key = str(user_id_or_username).lower()
        if str_key in self._users_by_username:
            return self._users_by_username[str_key]

        return None

    def update_profile(self, user_id: Union[int, str], **kwargs: Any) -> User:
        """Updates specific fields of an existing user profile.

        Raises:
            ProfileNotFoundError, InvalidUsernameError, InvalidAgeError.
        """
        user = self.load_profile(user_id)
        self._unindex_user(user)

        if "username" in kwargs:
            new_uname = kwargs["username"]
            if new_uname.lower() != user.username.lower():
                ProfileValidator.validate_username(new_uname, self.get_existing_usernames())
            user.username = new_uname.strip()

        if "age" in kwargs:
            ProfileValidator.validate_age(kwargs["age"])
            user.age = kwargs["age"]

        if "full_name" in kwargs:
            user.full_name = kwargs["full_name"].strip()

        if "bio" in kwargs:
            user.bio = kwargs["bio"].strip()

        if "country" in kwargs:
            user.country = kwargs["country"]

        if "language" in kwargs:
            user.language = kwargs["language"]

        for key, val in kwargs.items():
            if hasattr(user, key) and key not in {"id", "username", "age", "full_name", "bio", "country", "language"}:
                setattr(user, key, val)

        user.activity_level = ProfileStatistics.calculate_activity_level(user)
        user.social_score = ProfileStatistics.calculate_social_score(user)

        self._index_user(user)
        logger.info(f"ProfileManager: Updated profile for @{user.username} (ID: {user.id})")
        return user

    def delete_profile(self, user_id: Union[int, str]) -> bool:
        """Deletes a user profile from the registry.

        Raises:
            ProfileNotFoundError.
        """
        user = self.load_profile(user_id)
        self._unindex_user(user)
        logger.info(f"ProfileManager: Deleted profile for @{user.username} (ID: {user.id})")
        return True

    def save_profile(self, user: User) -> Path:
        """Persists the entire active user registry back to users.json on disk."""
        loader = DataLoader(data_dir=self.data_dir, use_cache=False)
        all_dicts = [u.to_dict() for u in self.list_all_users()]
        saved_path = loader.save_dataset("users", all_dicts)
        logger.info(f"ProfileManager: Saved {len(all_dicts)} user profiles to disk at {saved_path}")
        return saved_path

    def find_users(self, query: str) -> List[User]:
        """Case-insensitive search across username, full_name, and bio."""
        if not query:
            return []
        q = query.lower().strip()
        results = []
        for user in self.list_all_users():
            if q in user.username.lower() or q in user.full_name.lower() or q in user.bio.lower():
                results.append(user)
        return results

    def search_users(self, by: str, value: Any) -> List[User]:
        """Searches users matching specific field criteria (e.g. by='country', value='USA')."""
        results = []
        val_str = str(value).lower().strip()
        for user in self.list_all_users():
            user_val = getattr(user, by, None)
            if isinstance(user_val, list):
                if any(str(item).lower().strip() == val_str for item in user_val):
                    results.append(user)
            elif user_val is not None and str(user_val).lower().strip() == val_str:
                results.append(user)
        return results

    def list_all_users(self) -> List[User]:
        """Returns a list of all registered User instances."""
        return list(self._users_by_username.values())
