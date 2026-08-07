"""Actors API router."""

from fastapi import APIRouter, Query, HTTPException, status
from src.database.repository import ActorRepository
from src.api.schemas.common_schema import success_response

router = APIRouter(prefix="/actors", tags=["Actors"])


@router.get("", summary="List actors")
def list_actors(page: int = Query(1, ge=1), limit: int = Query(20, ge=1, le=100)):
    """Retrieves paginated actors."""
    repo = ActorRepository()
    offset = (page - 1) * limit
    actors = repo.get_all(limit=limit, offset=offset)
    total = repo.count()
    return success_response(data=actors, message="Actors retrieved", page=page, limit=limit, total_items=total)


@router.get("/{actor_id}", summary="Get actor details")
def get_actor_by_id(actor_id: str):
    """Retrieves actor details by ID."""
    repo = ActorRepository()
    actor = repo.get_by_id(actor_id)
    if not actor:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Actor not found.")
    return success_response(data=actor, message="Actor details retrieved")
