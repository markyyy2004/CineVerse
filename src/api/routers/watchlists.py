"""Watchlist APIs router."""

import uuid
from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel
from src.database.repository import WatchlistRepository
from src.api.schemas.common_schema import success_response

router = APIRouter(prefix="/watchlist", tags=["Watchlists"])


class WatchlistAddSchema(BaseModel):
    user_id: str
    movie_id: str


@router.post("/add", summary="Add movie to user watchlist")
def add_to_watchlist(payload: WatchlistAddSchema):
    """Adds movie to user watchlist."""
    repo = WatchlistRepository()
    new_id = str(uuid.uuid4())[:8]
    item = {
        "id": new_id,
        "user_id": payload.user_id,
        "movie_id": payload.movie_id,
        "added_date": "2026-08-07",
    }
    repo.create(item)
    return success_response(data=item, message="Movie added to watchlist")


@router.post("/remove", summary="Remove movie from watchlist")
def remove_from_watchlist(payload: WatchlistAddSchema):
    """Removes movie from user watchlist."""
    repo = WatchlistRepository()
    items = repo.find_by({"user_id": payload.user_id, "movie_id": payload.movie_id})
    for item in items:
        repo.delete(item["id"])
    return success_response(data={"user_id": payload.user_id, "movie_id": payload.movie_id}, message="Movie removed from watchlist")


@router.get("/{user_id}", summary="Get user watchlist items")
def get_user_watchlist(user_id: str):
    """Retrieves user watchlist items."""
    repo = WatchlistRepository()
    items = repo.find_by({"user_id": user_id})
    return success_response(data=items, message="User watchlist retrieved")
