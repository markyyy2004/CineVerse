"""Unit tests for TMDBService and TMDB movie metadata processing."""

import pytest
from src.services.tmdb_service import TMDBService, TMDB_IMAGE_BASE_URL, FALLBACK_POSTER, FALLBACK_BACKDROP
from src.models.movie import Movie


def test_poster_url_generation():
    """Verifies TMDBService correctly formats poster URLs and fallbacks."""
    url = TMDBService.get_poster_url("/gEU2QniE6E77NI6lCU6MxlNBvIx.jpg", size="w500")
    assert url == f"{TMDB_IMAGE_BASE_URL}/w500/gEU2QniE6E77NI6lCU6MxlNBvIx.jpg"

    fallback = TMDBService.get_poster_url(None)
    assert fallback == FALLBACK_POSTER


def test_backdrop_url_generation():
    """Verifies TMDBService correctly formats backdrop URLs and fallbacks."""
    url = TMDBService.get_backdrop_url("/xJHokMbljvjADYdit5fKSuVQwOZ.jpg", size="w1280")
    assert url == f"{TMDB_IMAGE_BASE_URL}/w1280/xJHokMbljvjADYdit5fKSuVQwOZ.jpg"

    fallback = TMDBService.get_backdrop_url("")
    assert fallback == FALLBACK_BACKDROP


def test_extract_youtube_trailer_id():
    """Verifies trailer key extraction logic from TMDB videos payload."""
    sample_videos = {
        "results": [
            {"site": "YouTube", "type": "Teaser", "key": "teaser123", "official": False},
            {"site": "YouTube", "type": "Trailer", "key": "official_trailer_key", "official": True},
            {"site": "Vimeo", "type": "Trailer", "key": "vimeo_key", "official": True},
        ]
    }
    key = TMDBService.extract_youtube_trailer_id(sample_videos)
    assert key == "official_trailer_key"


def test_movie_model_with_tmdb_fields():
    """Verifies Movie model serialization with TMDB attributes."""
    m_dict = {
        "movie_id": "m155",
        "title": "The Dark Knight",
        "release_year": 2008,
        "duration_minutes": 152,
        "synopsis": "Batman battles the Joker.",
        "director_id": "d1",
        "tmdb_id": "155",
        "poster_path": "/qJ2tW6WMUDux911r6m7haRef0WH.jpg",
        "backdrop_path": "/nMKFuGd2CShB0k2U6f9589d9hi9.jpg",
        "youtube_video_id": "EXeTwQWrcwY",
        "tagline": "Welcome to a world without rules.",
    }
    movie = Movie.from_dict(m_dict)
    assert movie.tmdb_id == "155"
    assert movie.poster_path == "/qJ2tW6WMUDux911r6m7haRef0WH.jpg"
    assert movie.youtube_video_id == "EXeTwQWrcwY"

    d = movie.to_dict()
    assert d["tmdb_id"] == "155"
    assert d["tagline"] == "Welcome to a world without rules."
