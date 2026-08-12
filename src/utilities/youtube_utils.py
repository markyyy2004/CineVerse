"""Utility functions for YouTube trailer URL parsing and video ID extraction."""

import re
from typing import Optional


def extract_youtube_video_id(url_or_id: Optional[str]) -> str:
    """Extracts standard 11-character YouTube video ID from various URL formats or plain ID."""
    if not url_or_id:
        return ""

    url_str = str(url_or_id).strip()

    # Plain 11-character video ID
    if re.match(r"^[a-zA-Z0-9_-]{11}$", url_str):
        return url_str

    # Regex patterns for standard YouTube URLs
    patterns = [
        r"(?:v=|\/embed\/|\/v\/|\/shorts\/|youtu\.be\/|\/e\/)([a-zA-Z0-9_-]{11})",
        r"youtube\.com\/watch\?.*v=([a-zA-Z0-9_-]{11})",
    ]

    for pattern in patterns:
        match = re.search(pattern, url_str)
        if match:
            return match.group(1)

    return ""
