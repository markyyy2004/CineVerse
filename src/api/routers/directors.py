"""Directors API router."""

from fastapi import APIRouter, Query, HTTPException, status
from src.database.repository import DirectorRepository
from src.api.schemas.common_schema import success_response

router = APIRouter(prefix="/directors", tags=["Directors"])


@router.get("", summary="List directors")
def list_directors(page: int = Query(1, ge=1), limit: int = Query(20, ge=1, le=100)):
    """Retrieves paginated directors."""
    repo = DirectorRepository()
    offset = (page - 1) * limit
    directors = repo.get_all(limit=limit, offset=offset)
    total = repo.count()
    return success_response(data=directors, message="Directors retrieved", page=page, limit=limit, total_items=total)


@router.get("/{director_id}", summary="Get director details")
def get_director_by_id(director_id: str):
    """Retrieves director details by ID."""
    repo = DirectorRepository()
    director = repo.get_by_id(director_id)
    if not director:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Director not found.")
    return success_response(data=director, message="Director details retrieved")
