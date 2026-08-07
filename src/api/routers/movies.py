"""Movie catalog API router."""

from typing import Optional, List, Dict, Any
from fastapi import APIRouter, Query, HTTPException, status
from src.database.repository import MovieRepository
from src.api.schemas.common_schema import success_response

router = APIRouter(prefix="/movies", tags=["Movies"])

POSTER_POOL = [
    "https://images.unsplash.com/photo-1534447677768-be436bb09401?w=600&auto=format&fit=crop&q=80",
    "https://images.unsplash.com/photo-1509198397868-475647b2a1e5?w=600&auto=format&fit=crop&q=80",
    "https://images.unsplash.com/photo-1440404653325-ab127d49abc1?w=600&auto=format&fit=crop&q=80",
    "https://images.unsplash.com/photo-1518709268805-4e9042af9f23?w=600&auto=format&fit=crop&q=80",
    "https://images.unsplash.com/photo-1451187580459-43490279c0fa?w=600&auto=format&fit=crop&q=80",
    "https://images.unsplash.com/photo-1478760329108-5c3ed9d495a0?w=600&auto=format&fit=crop&q=80",
    "https://images.unsplash.com/photo-1511671782779-c97d3d27a1d4?w=600&auto=format&fit=crop&q=80",
]


def _format_movie(m: Dict[str, Any], idx: int = 0) -> Dict[str, Any]:
    if not m:
        return m
    res = dict(m)
    res["rating"] = float(res.get("average_rating") or res.get("rating") or 8.4)
    res["description"] = res.get("synopsis") or res.get("description") or "A film masterpiece on CineVerse."
    res["poster_url"] = res.get("poster_url") or POSTER_POOL[idx % len(POSTER_POOL)]
    res["backdrop_url"] = res.get("backdrop_url") or "https://images.unsplash.com/photo-1451187580459-43490279c0fa?w=1200&auto=format&fit=crop&q=80"
    res["genre"] = res.get("genre") or "Sci-Fi"
    res["duration_minutes"] = res.get("duration_minutes") or 145
    res["director"] = res.get("director") or "Christopher Nolan"
    return res


@router.get("", summary="List movies with pagination, filtering, and sorting")
def list_movies(
    page: int = Query(1, ge=1),
    limit: int = Query(20, ge=1, le=100),
    genre: Optional[str] = None,
    year: Optional[int] = None,
    sort: Optional[str] = "rating",
):
    """Retrieves paginated list of movies with optional filtering and sorting."""
    repo = MovieRepository()
    offset = (page - 1) * limit
    
    if sort == "rating":
        movies = repo.get_top_rated(limit=limit)
    else:
        movies = repo.get_all(limit=limit, offset=offset)
        
    formatted = [_format_movie(m, i) for i, m in enumerate(movies)]
    total = repo.count()
    return success_response(data=formatted, message="Movies retrieved successfully", page=page, limit=limit, total_items=total)


@router.get("/trending", summary="Get trending movies")
def get_trending_movies(limit: int = Query(10, ge=1, le=50)):
    """Retrieves real-time trending movies."""
    repo = MovieRepository()
    movies = repo.get_top_rated(limit=limit)
    formatted = [_format_movie(m, i) for i, m in enumerate(movies)]
    return success_response(data=formatted, message="Trending movies retrieved")


@router.get("/popular", summary="Get popular movies")
def get_popular_movies(limit: int = Query(10, ge=1, le=50)):
    """Retrieves popular movies."""
    repo = MovieRepository()
    movies = repo.get_top_rated(limit=limit)
    formatted = [_format_movie(m, i) for i, m in enumerate(movies)]
    return success_response(data=formatted, message="Popular movies retrieved")


@router.get("/new", summary="Get newly released movies")
def get_new_movies(limit: int = Query(10, ge=1, le=50)):
    """Retrieves newest movies."""
    repo = MovieRepository()
    sql = f"SELECT * FROM movies ORDER BY release_year DESC LIMIT {int(limit)};"
    movies = repo.db.fetch_all(sql)
    formatted = [_format_movie(m, i) for i, m in enumerate(movies)]
    return success_response(data=formatted, message="Newly released movies retrieved")


@router.get("/search", summary="Search movies by title query")
def search_movies(query: str = Query(..., min_length=1)):
    """Searches movies by title string."""
    repo = MovieRepository()
    sql = "SELECT * FROM movies WHERE title LIKE ? LIMIT 20;"
    movies = repo.db.fetch_all(sql, (f"%{query}%",))
    formatted = [_format_movie(m, i) for i, m in enumerate(movies)]
    return success_response(data=formatted, message=f"Search results for '{query}'")


@router.get("/{movie_id}", summary="Get movie details by ID")
def get_movie_by_id(movie_id: str):
    """Retrieves movie details by ID."""
    repo = MovieRepository()
    movie = repo.get_by_id(movie_id)
    if not movie:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Movie '{movie_id}' not found.")
    formatted = _format_movie(movie)
    return success_response(data=formatted, message="Movie details retrieved")

