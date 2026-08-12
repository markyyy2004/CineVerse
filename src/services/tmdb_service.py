import os
import json
import urllib.parse
import urllib.request
import logging
from typing import Dict, List, Any, Optional, Union

logger = logging.getLogger(__name__)

TMDB_API_BASE_URL = "https://api.themoviedb.org/3"
TMDB_IMAGE_BASE_URL = "https://image.tmdb.org/t/p"

# Known fallback high-quality Unsplash image URLs for offline mode or missing posters
FALLBACK_POSTER = "https://images.unsplash.com/photo-1534447677768-be436bb09401?w=600&auto=format&fit=crop&q=80"
FALLBACK_BACKDROP = "https://images.unsplash.com/photo-1451187580459-43490279c0fa?w=1200&auto=format&fit=crop&q=80"


class TMDBService:
    """Service client for interacting with The Movie Database (TMDB) REST API."""

    def __init__(self, api_key: Optional[str] = None):
        """Initializes TMDBService with API key."""
        self.api_key = api_key or os.getenv("TMDB_API_KEY", "")

    @staticmethod
    def get_poster_url(poster_path: Optional[str], size: str = "w500") -> str:
        """Constructs full TMDB CDN image URL for poster image."""
        if not poster_path:
            return FALLBACK_POSTER
        if poster_path.startswith("http"):
            return poster_path
        clean_path = poster_path if poster_path.startswith("/") else f"/{poster_path}"
        return f"{TMDB_IMAGE_BASE_URL}/{size}{clean_path}"

    @staticmethod
    def get_backdrop_url(backdrop_path: Optional[str], size: str = "w1280") -> str:
        """Constructs full TMDB CDN image URL for backdrop header image."""
        if not backdrop_path:
            return FALLBACK_BACKDROP
        if backdrop_path.startswith("http"):
            return backdrop_path
        clean_path = backdrop_path if backdrop_path.startswith("/") else f"/{backdrop_path}"
        return f"{TMDB_IMAGE_BASE_URL}/{size}{clean_path}"

    @staticmethod
    def get_profile_url(profile_path: Optional[str], size: str = "w185") -> Optional[str]:
        """Constructs full TMDB CDN image URL for cast profile avatar."""
        if not profile_path:
            return None
        if profile_path.startswith("http"):
            return profile_path
        clean_path = profile_path if profile_path.startswith("/") else f"/{profile_path}"
        return f"{TMDB_IMAGE_BASE_URL}/{size}{clean_path}"

    def _make_request(self, endpoint: str, params: Optional[Dict[str, Any]] = None) -> Optional[Dict[str, Any]]:
        """Makes an HTTP GET request to TMDB API."""
        if not self.api_key:
            logger.debug("TMDB_API_KEY is not configured.")
            return None

        query_params = {"api_key": self.api_key}
        if params:
            query_params.update(params)

        url = f"{TMDB_API_BASE_URL}{endpoint}?{urllib.parse.urlencode(query_params)}"
        req = urllib.request.Request(url, headers={"User-Agent": "CineVerse-App/1.0", "Accept": "application/json"})

        try:
            with urllib.request.urlopen(req, timeout=10) as response:
                if response.status == 200:
                    data = response.read().decode("utf-8")
                    return json.loads(data)
                logger.warning(f"TMDB request failed with status code {response.status}")
                return None
        except Exception as e:
            logger.error(f"Error requesting TMDB endpoint {endpoint}: {e}")
            return None

    def search_movies(self, query: str, page: int = 1) -> List[Dict[str, Any]]:
        """Searches TMDB for movies matching query string."""
        res = self._make_request("/search/movie", {"query": query, "page": page, "include_adult": "false"})
        if res and "results" in res:
            return res["results"]
        return []

    def get_movie_details(self, tmdb_id: Union[int, str], append_to_response: str = "videos,credits") -> Optional[Dict[str, Any]]:
        """Retrieves full movie details, cast credits, and videos from TMDB."""
        return self._make_request(f"/movie/{tmdb_id}", {"append_to_response": append_to_response})

    def get_popular_movies(self, page: int = 1) -> List[Dict[str, Any]]:
        """Retrieves popular movies list from TMDB."""
        res = self._make_request("/movie/popular", {"page": page})
        if res and "results" in res:
            return res["results"]
        return []

    def get_trending_movies(self, time_window: str = "day") -> List[Dict[str, Any]]:
        """Retrieves trending movies from TMDB."""
        res = self._make_request(f"/trending/movie/{time_window}")
        if res and "results" in res:
            return res["results"]
        return []

    @staticmethod
    def extract_youtube_trailer_id(videos_data: Optional[Dict[str, Any]]) -> Optional[str]:
        """Extracts best matching official YouTube trailer key from TMDB videos response."""
        if not videos_data or "results" not in videos_data:
            return None

        results = videos_data.get("results", [])
        youtube_videos = [v for v in results if v.get("site") == "YouTube"]
        if not youtube_videos:
            return None

        # 1. Prefer Official Trailers
        for v in youtube_videos:
            if v.get("type") == "Trailer" and v.get("official") is True:
                return v.get("key")

        # 2. Prefer any Trailer
        for v in youtube_videos:
            if v.get("type") == "Trailer":
                return v.get("key")

        # 3. Fallback to Teaser or any Video
        for v in youtube_videos:
            if v.get("type") in ("Teaser", "Clip", "Featurette"):
                return v.get("key")

        return youtube_videos[0].get("key") if youtube_videos else None
