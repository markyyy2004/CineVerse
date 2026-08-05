"""Helper functions and domain math utilities for CineVerse."""

from typing import Set, Any, List


def format_duration(minutes: int) -> str:
    """Formats runtime duration from minutes into hours and minutes.

    Args:
        minutes: Total runtime duration in minutes.

    Returns:
        str: Formatted duration string (e.g., '2h 15m').
    """
    if minutes <= 0:
        return "0m"
    hours = minutes // 60
    remaining_minutes = minutes % 60
    if hours > 0:
        return f"{hours}h {remaining_minutes}m"
    return f"{remaining_minutes}m"


def calculate_jaccard_similarity(set_a: Set[Any], set_b: Set[Any]) -> float:
    """Calculates Jaccard similarity coefficient between two sets.

    Args:
        set_a: First input set.
        set_b: Second input set.

    Returns:
        float: Jaccard similarity coefficient in range [0.0, 1.0].
    """
    if not set_a or not set_b:
        return 0.0
    intersection = len(set_a.intersection(set_b))
    union = len(set_a.union(set_b))
    return intersection / union if union > 0 else 0.0


def truncate_text(text: str, max_length: int = 100) -> str:
    """Truncates text to maximum length and appends ellipsis if needed.

    Args:
        text: Input string.
        max_length: Maximum allowed length.

    Returns:
        str: Truncated string.
    """
    if len(text) <= max_length:
        return text
    return text[: max_length - 3] + "..."
