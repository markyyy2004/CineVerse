"""Model versioning module providing semantic version management and comparison."""

import re
from typing import Tuple


class ModelVersioning:
    """Manages semantic model versions (e.g. v1.0.0, v1.1.0)."""

    @staticmethod
    def parse_version(version_str: str) -> Tuple[int, int, int]:
        """Parses version string into numeric tuple (major, minor, patch)."""
        clean = version_str.lstrip("vV")
        parts = clean.split(".")
        try:
            major = int(parts[0]) if len(parts) > 0 else 1
            minor = int(parts[1]) if len(parts) > 1 else 0
            patch = int(parts[2]) if len(parts) > 2 else 0
            return (major, minor, patch)
        except ValueError:
            return (1, 0, 0)

    @classmethod
    def increment_minor(cls, current_version: str) -> str:
        """Increments minor version (e.g. v1.0 -> v1.1)."""
        major, minor, patch = cls.parse_version(current_version)
        return f"v{major}.{minor + 1}.{patch}"

    @classmethod
    def increment_major(cls, current_version: str) -> str:
        """Increments major version (e.g. v1.2 -> v2.0)."""
        major, _, _ = cls.parse_version(current_version)
        return f"v{major + 1}.0.0"

    @classmethod
    def compare_versions(cls, v1: str, v2: str) -> int:
        """Returns 1 if v1 > v2, -1 if v1 < v2, 0 if equal."""
        t1 = cls.parse_version(v1)
        t2 = cls.parse_version(v2)
        if t1 > t2:
            return 1
        elif t1 < t2:
            return -1
        return 0
