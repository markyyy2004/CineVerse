"""CineVerse REST API Backend package (re-exporting from backend/ for backward compatibility)."""

from backend.app import app, create_app

__all__ = ["app", "create_app"]
