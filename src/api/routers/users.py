"""User management API router."""

import uuid
from typing import Optional
from fastapi import APIRouter, Depends, Query, HTTPException, status
from src.database.repository import UserRepository, FriendshipRepository
from src.api.schemas.user_schema import UserRegisterSchema, UserUpdateSchema
from src.api.schemas.common_schema import success_response, error_response
from src.api.dependencies import get_current_user

router = APIRouter(prefix="/users", tags=["Users"])


@router.get("", summary="List users with pagination")
def list_users(
    page: int = Query(1, ge=1),
    limit: int = Query(20, ge=1, le=100),
):
    """Retrieves paginated list of registered users."""
    repo = UserRepository()
    offset = (page - 1) * limit
    users = repo.get_all(limit=limit, offset=offset)
    total = repo.count()
    return success_response(data=users, message="Users retrieved", page=page, limit=limit, total_items=total)


@router.get("/{user_id}", summary="Get user by ID")
def get_user_by_id(user_id: str):
    """Retrieves single user by ID."""
    repo = UserRepository()
    user = repo.get_by_id(user_id)
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"User '{user_id}' not found.")
    return success_response(data=user, message="User details retrieved")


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
    return success_response(data=user_dict, message="User created successfully")


@router.put("/{user_id}", summary="Update user profile")
def update_user(user_id: str, payload: UserUpdateSchema):
    """Updates user profile data."""
    repo = UserRepository()
    if not repo.exists(user_id):
        raise HTTPException(status_code=404, detail="User not found")
    
    update_data = {k: v for k, v in payload.dict().items() if v is not None}
    repo.update(user_id, update_data)
    updated_user = repo.get_by_id(user_id)
    return success_response(data=updated_user, message="User profile updated")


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
    friends = f_repo.get_user_friends(user_id)
    return success_response(data={"user_id": user_id, "friends": friends}, message="Friends list retrieved")


@router.get("/{user_id}/profile", summary="Get complete user public profile")
def get_user_profile(user_id: str):
    """Retrieves comprehensive public user profile."""
    repo = UserRepository()
    user = repo.get_by_id(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return success_response(data=user, message="User public profile retrieved")
