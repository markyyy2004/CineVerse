"""Search APIs router."""

from fastapi import APIRouter, Query
from src.api.services.search_service import SearchService
from src.api.schemas.common_schema import success_response

router = APIRouter(prefix="/search", tags=["Search"])


@router.get("", summary="Universal cross-entity search")
def universal_search(query: str = Query(..., min_length=1), limit: int = Query(10, ge=1, le=50)):
    """Executes multi-entity universal search across movies, users, actors, directors, and communities."""
    service = SearchService()
    results = service.universal_search(query, limit=limit)
    return success_response(data=results, message=f"Universal search results for '{query}'")


@router.get("/movies", summary="Search movies only")
def search_movies_only(query: str = Query(..., min_length=1), limit: int = Query(10, ge=1, le=50)):
    """Searches movies by title."""
    service = SearchService()
    results = service.universal_search(query, limit=limit)["movies"]
    return success_response(data=results, message="Movie search results")


@router.get("/users", summary="Search users only")
def search_users_only(query: str = Query(..., min_length=1), limit: int = Query(10, ge=1, le=50)):
    """Searches user accounts by username or name."""
    service = SearchService()
    results = service.universal_search(query, limit=limit)["users"]
    return success_response(data=results, message="User search results")


@router.get("/actors", summary="Search actors only")
def search_actors_only(query: str = Query(..., min_length=1), limit: int = Query(10, ge=1, le=50)):
    """Searches actors by name."""
    service = SearchService()
    results = service.universal_search(query, limit=limit)["actors"]
    return success_response(data=results, message="Actor search results")


@router.get("/directors", summary="Search directors only")
def search_directors_only(query: str = Query(..., min_length=1), limit: int = Query(10, ge=1, le=50)):
    """Searches directors by name."""
    service = SearchService()
    results = service.universal_search(query, limit=limit)["directors"]
    return success_response(data=results, message="Director search results")


@router.get("/communities", summary="Search communities only")
def search_communities_only(query: str = Query(..., min_length=1), limit: int = Query(10, ge=1, le=50)):
    """Searches community groups."""
    service = SearchService()
    results = service.universal_search(query, limit=limit)["communities"]
    return success_response(data=results, message="Community search results")
