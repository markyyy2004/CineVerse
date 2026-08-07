"""Movie catalog API router."""

from typing import Optional
from fastapi import APIRouter, Query, HTTPException, status
from src.database.repository import MovieRepository
from src.api.schemas.common_schema import success_response

router = APIRouter(prefix="/movies", tags=["Movies"])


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
        
    total = repo.count()
    return success_response(data=movies, message="Movies retrieved successfully", page=page, limit=limit, total_items=total)


@router.get("/trending", summary="Get trending movies")
def get_trending_movies(limit: int = Query(10, ge=1, le=50)):
    """Retrieves real-time trending movies."""
    repo = MovieRepository()
    movies = repo.get_top_rated(limit=limit)
    return success_response(data=movies, message="Trending movies retrieved")


@router.get("/popular", summary="Get popular movies")
def get_popular_movies(limit: int = Query(10, ge=1, le=50)):
    """Retrieves popular movies."""
    repo = MovieRepository()
    movies = repo.get_top_rated(limit=limit)
    return success_response(data=movies, message="Popular movies retrieved")


@router.get("/new", summary="Get newly released movies")
def get_new_movies(limit: int = Query(10, ge=1, le=50)):
    """Retrieves newest movies."""
    repo = MovieRepository()
    sql = f"SELECT * FROM movies ORDER BY release_year DESC LIMIT {int(limit)};"
    movies = repo.db.fetch_all(sql)
    return success_response(data=movies, message="Newly released movies retrieved")


@router.get("/search", summary="Search movies by title query")
def search_movies(query: str = Query(..., min_length=1)):
    """Searches movies by title string."""
    repo = MovieRepository()
    sql = "SELECT * FROM movies WHERE title LIKE ? LIMIT 20;"
    movies = repo.db.fetch_all(sql, (f"%{query}%",))
    return success_response(data=movies, message=f"Search results for '{query}'")


@router.get("/{movie_id}", summary="Get movie details by ID")
def get_movie_by_id(movie_id: str):
    """Retrieves movie details by ID."""
    repo = MovieRepository()
    movie = repo.get_by_id(movie_id)
    if not movie:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Movie '{movie_id}' not found.")
    return success_response(data=movie, message="Movie details retrieved")
