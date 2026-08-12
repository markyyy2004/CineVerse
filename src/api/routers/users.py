"""User management API router with real activity metric calculation."""

import uuid
from typing import Optional
from fastapi import APIRouter, Depends, Query, HTTPException, status
from src.database.repository import UserRepository, FriendshipRepository, RatingRepository, ReviewRepository, WatchlistRepository
from src.api.schemas.user_schema import UserRegisterSchema, UserUpdateSchema
from src.api.schemas.common_schema import success_response, error_response
from src.api.dependencies import get_current_user

router = APIRouter(prefix="/users", tags=["Users"])


def _format_user_profile(user: dict) -> dict:
    if not user:
        return user
    u = dict(user)
    u_id = str(u.get("id"))
    r_repo = RatingRepository()
    rev_repo = ReviewRepository()
    w_repo = WatchlistRepository()

    r_cnt = r_repo.db.fetch_one("SELECT COUNT(*) as cnt FROM ratings WHERE user_id = ?", (u_id,))
    rev_cnt = rev_repo.db.fetch_one("SELECT COUNT(*) as cnt FROM reviews WHERE user_id = ?", (u_id,))
    w_cnt = w_repo.db.fetch_one("SELECT COUNT(*) as cnt FROM watchlists WHERE user_id = ?", (u_id,))

    u["movies_watched_count"] = r_cnt["cnt"] if r_cnt else 0
    u["reviews_count"] = rev_cnt["cnt"] if rev_cnt else 0
    u["watchlist_count"] = w_cnt["cnt"] if w_cnt else 0
    u["avatar_url"] = u.get("avatar_url") or "https://images.unsplash.com/photo-1534528741775-53994a69daeb?w=200&auto=format&fit=crop&q=80"
    return u


@router.get("", summary="List users with pagination")
def list_users(
    page: int = Query(1, ge=1),
    limit: int = Query(20, ge=1, le=100),
):
    """Retrieves paginated list of registered users."""
    repo = UserRepository()
    offset = (page - 1) * limit
    users = repo.get_all(limit=limit, offset=offset)
    formatted = [_format_user_profile(u) for u in users]
    total = repo.count()
    return success_response(data=formatted, message="Users retrieved", page=page, limit=limit, total_items=total)


@router.get("/{user_id}", summary="Get user by ID")
def get_user_by_id(user_id: str):
    """Retrieves single user by ID with calculated activity counts."""
    repo = UserRepository()
    user = repo.get_by_id(user_id)
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"User '{user_id}' not found.")
    formatted = _format_user_profile(user)
    return success_response(data=formatted, message="User details retrieved")


@router.post("", summary="Create user (Admin endpoint)")
def create_user(payload: UserRegisterSchema):
    """Creates a new user record."""
    repo = UserRepository()
    if repo.get_by_username(payload.username):
        raise HTTPException(status_code=400, detail="Username already exists")
    
    new_id = str(uuid.uuid4())[:8]
    user_dict = {
        "id": new_id,
        "username": payload.username,
        "full_name": payload.full_name,
        "age": payload.age,
        "bio": payload.bio,
    }
    repo.create(user_dict)
    return success_response(data=_format_user_profile(user_dict), message="User created successfully")


@router.put("/{user_id}", summary="Update user profile")
def update_user(user_id: str, payload: UserUpdateSchema):
    """Updates user profile data."""
    repo = UserRepository()
    if not repo.exists(user_id):
        raise HTTPException(status_code=404, detail="User not found")
    
    update_data = {k: v for k, v in payload.dict().items() if v is not None}
    repo.update(user_id, update_data)
    updated_user = repo.get_by_id(user_id)
    return success_response(data=_format_user_profile(updated_user), message="User profile updated")


@router.delete("/{user_id}", summary="Delete user account")
def delete_user(user_id: str):
    """Deletes user account."""
    repo = UserRepository()
    if not repo.exists(user_id):
        raise HTTPException(status_code=404, detail="User not found")
    repo.delete(user_id)
    return success_response(data={"id": user_id}, message="User account deleted")


@router.get("/{user_id}/friends", summary="Get user friends list")
def get_user_friends(user_id: str):
    """Retrieves friends of specified user."""
    f_repo = FriendshipRepository()
    u_repo = UserRepository()
    friend_ids = f_repo.get_user_friends(user_id)
    friends = []
    for fid in friend_ids:
        f_user = u_repo.get_by_id(fid)
        if f_user:
            friends.append(_format_user_profile(f_user))
    return success_response(data={"user_id": user_id, "friends": friends}, message="Friends list retrieved")


@router.get("/{user_id}/profile", summary="Get complete user public profile")
def get_user_profile(user_id: str):
    """Retrieves comprehensive public user profile."""
    repo = UserRepository()
    user = repo.get_by_id(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    formatted = _format_user_profile(user)
    return success_response(data=formatted, message="User public profile retrieved")
