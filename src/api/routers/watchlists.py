"""Watchlist APIs router with movie detail population and duplicate prevention."""

import uuid
from datetime import datetime
from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel
from src.database.repository import WatchlistRepository, MovieRepository
from src.api.schemas.common_schema import success_response

router = APIRouter(prefix="/watchlist", tags=["Watchlists"])


class WatchlistAddSchema(BaseModel):
    user_id: str
    movie_id: str


@router.post("/add", summary="Add movie to user watchlist")
def add_to_watchlist(payload: WatchlistAddSchema):
    """Adds movie to user watchlist, avoiding duplicate entries."""
    repo = WatchlistRepository()
    movie_repo = MovieRepository()
    from src.api.routers.movies import _format_movie

    # Check for existing watchlist item
    existing = repo.find_by({"user_id": payload.user_id, "movie_id": payload.movie_id})
    if existing:
        item = existing[0]
    else:
        new_id = str(uuid.uuid4())[:8]
        date_str = datetime.utcnow().strftime("%Y-%m-%d")
        item = {
            "id": new_id,
            "user_id": payload.user_id,
            "movie_id": payload.movie_id,
            "added_date": date_str,
        }
        repo.create(item)

    # Attach formatted movie details
    m_data = movie_repo.get_by_id(payload.movie_id)
    if m_data:
        item["movie"] = _format_movie(m_data)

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
    """Retrieves user watchlist items with full movie card details."""
    repo = WatchlistRepository()
    movie_repo = MovieRepository()
    from src.api.routers.movies import _format_movie

    raw_items = repo.find_by({"user_id": user_id})
    formatted_items = []
    for item in raw_items:
        it = dict(item)
        m_data = movie_repo.get_by_id(it["movie_id"])
        if m_data:
            it["movie"] = _format_movie(m_data)
        formatted_items.append(it)

    return success_response(data=formatted_items, message="User watchlist retrieved")
