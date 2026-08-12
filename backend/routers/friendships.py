"""Friendship social graph APIs router."""

from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel
from src.database.repository import FriendshipRepository
from src.api.schemas.common_schema import success_response

router = APIRouter(prefix="/friendships", tags=["Friendships"])


class FriendshipActionSchema(BaseModel):
    user_id: str
    friend_id: str


@router.post("/add", summary="Connect with a friend")
def add_friend(payload: FriendshipActionSchema):
    """Adds a friend connection."""
    repo = FriendshipRepository()
    repo.create({"user_id": payload.user_id, "friend_id": payload.friend_id})
    return success_response(data={"user_id": payload.user_id, "friend_id": payload.friend_id}, message="Friend added successfully")


@router.delete("/remove", summary="Remove a friend connection")
def remove_friend(payload: FriendshipActionSchema):
    """Removes a friend connection."""
    repo = FriendshipRepository()
    repo.db.execute_query("DELETE FROM friendships WHERE user_id = ? AND friend_id = ?;", (payload.user_id, payload.friend_id))
    return success_response(data={"user_id": payload.user_id, "friend_id": payload.friend_id}, message="Friend removed successfully")


@router.get("/{user_id}", summary="Get user friends list")
def get_friends(user_id: str):
    """Retrieves friends for specified user."""
    repo = FriendshipRepository()
    friends = repo.get_user_friends(user_id)
    return success_response(data={"user_id": user_id, "friends": friends}, message="Friends list retrieved")
