"""Community groups API router."""

import uuid
from typing import Optional
from fastapi import APIRouter, Query, HTTPException, status
from pydantic import BaseModel
from src.database.repository import CommunityRepository
from src.api.schemas.common_schema import success_response

router = APIRouter(prefix="/communities", tags=["Communities"])


class CommunityCreateSchema(BaseModel):
    name: str
    description: str
    category: Optional[str] = "General"


@router.get("", summary="List communities with pagination")
def list_communities(page: int = Query(1, ge=1), limit: int = Query(20, ge=1, le=100)):
    """Retrieves paginated communities."""
    repo = CommunityRepository()
    offset = (page - 1) * limit
    comms = repo.get_all(limit=limit, offset=offset)
    total = repo.count()
    return success_response(data=comms, message="Communities retrieved", page=page, limit=limit, total_items=total)


@router.get("/{community_id}", summary="Get community details")
def get_community_by_id(community_id: str):
    """Retrieves community details by ID."""
    repo = CommunityRepository()
    comm = repo.get_by_id(community_id)
    if not comm:
        raise HTTPException(status_code=404, detail="Community not found")
    return success_response(data=comm, message="Community details retrieved")


@router.post("", summary="Create a new community group")
def create_community(payload: CommunityCreateSchema):
    """Creates a new community group."""
    repo = CommunityRepository()
    new_id = str(uuid.uuid4())[:8]
    comm_dict = {
        "id": new_id,
        "name": payload.name,
        "description": payload.description,
        "category": payload.category,
        "member_count": 1,
    }
    repo.create(comm_dict)
    return success_response(data=comm_dict, message="Community created successfully")


@router.post("/{community_id}/join", summary="Join community group")
def join_community(community_id: str, user_id: str = Query("1")):
    """Joins user to community group."""
    repo = CommunityRepository()
    if not repo.exists(community_id):
        raise HTTPException(status_code=404, detail="Community not found")
    repo.db.execute_query("UPDATE communities SET member_count = member_count + 1 WHERE id = ?;", (community_id,))
    return success_response(data={"community_id": community_id, "user_id": user_id}, message="Joined community group successfully")


@router.post("/{community_id}/leave", summary="Leave community group")
def leave_community(community_id: str, user_id: str = Query("1")):
    """Leaves user from community group."""
    repo = CommunityRepository()
    if not repo.exists(community_id):
        raise HTTPException(status_code=404, detail="Community not found")
    repo.db.execute_query("UPDATE communities SET member_count = MAX(1, member_count - 1) WHERE id = ?;", (community_id,))
    return success_response(data={"community_id": community_id, "user_id": user_id}, message="Left community group successfully")
