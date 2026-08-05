"""Profile exporter module for exporting User profiles to JSON, TXT, and future formats."""

import json
from pathlib import Path
from typing import Optional, Union

from config.settings import settings
from src.models.user import User
from src.user_management.profile_formatter import ProfileFormatter
from src.user_management.profile_statistics import ProfileStatistics
from src.user_management.profile_utils import logger

EXPORTS_DIR: Path = settings.BASE_DIR / "exports"


class ProfileExporter:
    """Exports user profile data and statistics to disk in various formats."""

    @staticmethod
    def export_profile_json(user: User, export_dir: Optional[Path] = None) -> Path:
        """Exports full user profile payload and statistics to a JSON file.

        Args:
            user: User object to export.
            export_dir: Destination directory. Defaults to BASE_DIR / 'exports'.

        Returns:
            Path to generated JSON export file.
        """
        target_dir = export_dir or EXPORTS_DIR
        target_dir.mkdir(parents=True, exist_ok=True)
        file_path = target_dir / f"{user.username}_profile.json"

        data = user.to_dict()
        data["statistics"] = ProfileStatistics.get_profile_statistics(user)

        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

        logger.info(f"ProfileExporter: Exported JSON profile for @{user.username} to {file_path}")
        return file_path

    @staticmethod
    def export_profile_txt(user: User, export_dir: Optional[Path] = None) -> Path:
        """Exports formatted CLI summary card of user profile to a TXT file.

        Args:
            user: User object to export.
            export_dir: Destination directory. Defaults to BASE_DIR / 'exports'.

        Returns:
            Path to generated TXT export file.
        """
        target_dir = export_dir or EXPORTS_DIR
        target_dir.mkdir(parents=True, exist_ok=True)
        file_path = target_dir / f"{user.username}_profile.txt"

        formatted_card = ProfileFormatter.format_profile_cli(user)

        with open(file_path, "w", encoding="utf-8") as f:
            f.write(formatted_card)

        logger.info(f"ProfileExporter: Exported TXT profile for @{user.username} to {file_path}")
        return file_path

    @staticmethod
    def export_profile(
        user: User, fmt: str = "json", export_dir: Optional[Path] = None
    ) -> Path:
        """Generic export router method supporting 'json' and 'txt' formats.

        Args:
            user: User object to export.
            fmt: Format string ('json' or 'txt').
            export_dir: Target directory.

        Returns:
            Path to generated file.

        Raises:
            ValueError: If format is unsupported.
        """
        clean_fmt = fmt.lower().strip()
        if clean_fmt == "json":
            return ProfileExporter.export_profile_json(user, export_dir)
        elif clean_fmt == "txt":
            return ProfileExporter.export_profile_txt(user, export_dir)
        else:
            raise ValueError(f"Unsupported export format '{fmt}'. Choose 'json' or 'txt'.")
