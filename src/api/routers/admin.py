"""Admin management and catalog control REST API endpoints."""

import uuid
from datetime import datetime
from typing import Dict, Any, List, Optional
from fastapi import APIRouter, Depends, Query, HTTPException, status

from src.api.dependencies import require_admin
from src.api.schemas.common_schema import success_response
from src.api.schemas.movie_schema import MovieCreateSchema, MovieUpdateSchema
from src.database.repository import MovieRepository, UserRepository, ReviewRepository, CommunityRepository
from src.services.admin_service import AdminService
from src.utilities.youtube_utils import extract_youtube_video_id
from src.utilities.redis_client import default_redis_client

router = APIRouter(prefix="/admin", tags=["Admin Management"])


@router.get("/dashboard", summary="Admin Dashboard Statistics Overview")
def get_admin_dashboard(current_admin: Dict[str, Any] = Depends(require_admin)):
    """Retrieves high-level platform stats and recent activity logs for admin dashboard."""
    admin_service = AdminService()
    analytics = admin_service.get_system_analytics()
    recent_logs = admin_service.get_activity_logs(limit=10)
    return success_response(
        data={"analytics": analytics, "recent_logs": recent_logs},
        message="Admin dashboard statistics retrieved successfully",
    )


@router.get("/movies", summary="Admin Catalog Movie Management List")
def list_admin_movies(
    page: int = Query(1, ge=1),
    limit: int = Query(20, ge=1, le=100),
    search: Optional[str] = None,
    featured: Optional[bool] = None,
    trending: Optional[bool] = None,
    current_admin: Dict[str, Any] = Depends(require_admin),
):
    """Retrieves paginated list of movies including inactive/draft items for catalog management."""
    repo = MovieRepository()
    offset = (page - 1) * limit

    where_clauses = ["1=1"]
    params: List[Any] = []

    if search:
        where_clauses.append("(title LIKE ? OR synopsis LIKE ?)")
        params.extend([f"%{search}%", f"%{search}%"])

    if featured is not None:
        where_clauses.append("featured = ?")
        params.append(1 if featured else 0)

    if trending is not None:
        where_clauses.append("trending = ?")
        params.append(1 if trending else 0)

    where_str = " AND ".join(where_clauses)
    sql = f"""
        SELECT * FROM movies
        WHERE {where_str}
        ORDER BY created_at DESC
        LIMIT {int(limit)} OFFSET {int(offset)};
    """
    count_sql = f"SELECT COUNT(*) as total FROM movies WHERE {where_str};"

    movies = repo.db.fetch_all(sql, tuple(params))
    count_res = repo.db.fetch_one(count_sql, tuple(params))
    total = count_res["total"] if count_res else 0

    # Attach YouTube Video ID extraction preview
    for m in movies:
        m["youtube_video_id"] = m.get("youtube_video_id") or extract_youtube_video_id(m.get("youtube_trailer_url"))

    return success_response(
        data=movies,
        message="Admin movie catalog list retrieved successfully",
        page=page,
        limit=limit,
        total_items=total,
    )


@router.post("/movies", summary="Create New Movie in Master Catalog")
def create_movie(
    payload: MovieCreateSchema,
    current_admin: Dict[str, Any] = Depends(require_admin),
):
    """Creates a new movie in CineVerse master catalog with full metadata controls."""
    repo = MovieRepository()
    admin_service = AdminService()

    movie_id = str(uuid.uuid4())[:8]

    # Validate IMDb rating bounds if provided
    if payload.imdb_rating is not None and (payload.imdb_rating < 0.0 or payload.imdb_rating > 10.0):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="IMDb rating must be between 0.0 and 10.0",
        )

    # YouTube Trailer parsing
    youtube_video_id = extract_youtube_video_id(payload.youtube_trailer_url)

    movie_dict = {
        "id": movie_id,
        "title": payload.title,
        "original_title": payload.original_title or payload.title,
        "synopsis": payload.overview or payload.synopsis or "",
        "release_year": payload.release_year or 2024,
        "duration_minutes": payload.runtime or payload.duration_minutes or 120,
        "poster_url": payload.poster_url or "",
        "backdrop_url": payload.backdrop_url or "",
        "director_id": payload.director_id if payload.director_id else None,
        "studio_id": payload.studio_id if payload.studio_id else None,
        "country_id": payload.country_id if payload.country_id else None,
        "language_id": payload.language_id if payload.language_id else None,
        "average_rating": 0.0,
        "vote_count": 0,
        "imdb_rating": float(payload.imdb_rating or 0.0),
        "imdb_vote_count": int(payload.imdb_vote_count or 0),
        "imdb_url": payload.imdb_url or "",
        "youtube_trailer_url": payload.youtube_trailer_url or "",
        "youtube_video_id": youtube_video_id,
        "popularity": float(payload.popularity or 0.0),
        "featured": 1 if payload.featured else 0,
        "trending": 1 if payload.trending else 0,
        "is_active": 1,
    }

    repo.create(movie_dict)

    # Clear cache
    default_redis_client.clear()


    # Log admin activity
    admin_service.log_activity(
        admin_id=str(current_admin.get("id")),
        action="CREATE_MOVIE",
        target_entity="movies",
        target_id=movie_id,
        details={"title": payload.title, "release_year": payload.release_year},
    )

    return success_response(data=movie_dict, message=f"Movie '{payload.title}' created successfully")


@router.get("/movies/{movie_id}", summary="Get Movie Details for Admin Editing")
def get_admin_movie_by_id(
    movie_id: str,
    current_admin: Dict[str, Any] = Depends(require_admin),
):
    """Retrieves complete movie record including admin fields for editing."""
    repo = MovieRepository()
    movie = repo.get_by_id(movie_id)
    if not movie:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Movie ID '{movie_id}' not found.",
        )
    return success_response(data=movie, message="Movie details retrieved successfully")


@router.put("/movies/{movie_id}", summary="Update Movie Metadata in Master Catalog")
def update_movie(
    movie_id: str,
    payload: MovieUpdateSchema,
    current_admin: Dict[str, Any] = Depends(require_admin),
):
    """Updates movie metadata in master catalog."""
    repo = MovieRepository()
    admin_service = AdminService()

    existing = repo.get_by_id(movie_id)
    if not existing:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Movie ID '{movie_id}' not found.",
        )

    # Validate IMDb rating if passed
    if payload.imdb_rating is not None and (payload.imdb_rating < 0.0 or payload.imdb_rating > 10.0):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="IMDb rating must be between 0.0 and 10.0",
        )

    update_data: Dict[str, Any] = {}

    if payload.title is not None:
        update_data["title"] = payload.title
    if payload.original_title is not None:
        update_data["original_title"] = payload.original_title
    if payload.overview is not None or payload.synopsis is not None:
        update_data["synopsis"] = payload.overview or payload.synopsis
    if payload.release_year is not None:
        update_data["release_year"] = payload.release_year
    if payload.runtime is not None or payload.duration_minutes is not None:
        update_data["duration_minutes"] = payload.runtime or payload.duration_minutes
    if payload.poster_url is not None:
        update_data["poster_url"] = payload.poster_url
    if payload.backdrop_url is not None:
        update_data["backdrop_url"] = payload.backdrop_url
    if payload.director_id is not None:
        update_data["director_id"] = payload.director_id if payload.director_id else None
    if payload.studio_id is not None:
        update_data["studio_id"] = payload.studio_id if payload.studio_id else None
    if payload.country_id is not None:
        update_data["country_id"] = payload.country_id if payload.country_id else None
    if payload.language_id is not None:
        update_data["language_id"] = payload.language_id if payload.language_id else None

    if payload.imdb_rating is not None:
        update_data["imdb_rating"] = float(payload.imdb_rating)
    if payload.imdb_vote_count is not None:
        update_data["imdb_vote_count"] = int(payload.imdb_vote_count)
    if payload.imdb_url is not None:
        update_data["imdb_url"] = payload.imdb_url
    if payload.youtube_trailer_url is not None:
        update_data["youtube_trailer_url"] = payload.youtube_trailer_url
        update_data["youtube_video_id"] = extract_youtube_video_id(payload.youtube_trailer_url)
    if payload.popularity is not None:
        update_data["popularity"] = float(payload.popularity)
    if payload.featured is not None:
        update_data["featured"] = 1 if payload.featured else 0
    if payload.trending is not None:
        update_data["trending"] = 1 if payload.trending else 0
    if payload.is_active is not None:
        update_data["is_active"] = 1 if payload.is_active else 0

    update_data["updated_at"] = datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S")

    repo.update(movie_id, update_data)

    # Clear cache
    default_redis_client.clear()


    # Audit log
    admin_service.log_activity(
        admin_id=str(current_admin.get("id")),
        action="UPDATE_MOVIE",
        target_entity="movies",
        target_id=movie_id,
        details={"updated_fields": list(update_data.keys())},
    )

    updated_movie = repo.get_by_id(movie_id)
    return success_response(data=updated_movie, message="Movie updated successfully")


@router.delete("/movies/{movie_id}", summary="Soft Delete / Remove Movie from Master Catalog")
def delete_movie(
    movie_id: str,
    hard_delete: bool = Query(False),
    current_admin: Dict[str, Any] = Depends(require_admin),
):
    """Soft deletes or hard deletes a movie record safely."""
    repo = MovieRepository()
    admin_service = AdminService()

    movie = repo.get_by_id(movie_id)
    if not movie:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Movie ID '{movie_id}' not found.",
        )

    if hard_delete:
        repo.delete(movie_id)
        action = "HARD_DELETE_MOVIE"
    else:
        # Soft delete
        now_str = datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S")
        repo.update(movie_id, {"is_active": 0, "deleted_at": now_str})
        action = "SOFT_DELETE_MOVIE"

    # Clear cache
    default_redis_client.clear()


    admin_service.log_activity(
        admin_id=str(current_admin.get("id")),
        action=action,
        target_entity="movies",
        target_id=movie_id,
        details={"title": movie.get("title")},
    )

    return success_response(data={"id": movie_id}, message=f"Movie '{movie.get('title')}' deleted successfully")


@router.get("/users", summary="Admin User List & Account Status Management")
def list_admin_users(
    page: int = Query(1, ge=1),
    limit: int = Query(20, ge=1, le=100),
    search: Optional[str] = None,
    role: Optional[str] = None,
    current_admin: Dict[str, Any] = Depends(require_admin),
):
    """Retrieves paginated user accounts for administration and status moderation."""
    user_repo = UserRepository()
    offset = (page - 1) * limit

    where_clauses = ["1=1"]
    params: List[Any] = []

    if search:
        where_clauses.append("(username LIKE ? OR full_name LIKE ? OR email LIKE ?)")
        params.extend([f"%{search}%", f"%{search}%", f"%{search}%"])

    if role:
        where_clauses.append("role = ?")
        params.append(role.upper())

    where_str = " AND ".join(where_clauses)
    sql = f"""
        SELECT id, username, full_name, email, role, is_active, join_date, activity_level, social_score, created_at
        FROM users
        WHERE {where_str}
        ORDER BY created_at DESC
        LIMIT {int(limit)} OFFSET {int(offset)};
    """
    count_sql = f"SELECT COUNT(*) as total FROM users WHERE {where_str};"

    users = user_repo.db.fetch_all(sql, tuple(params))
    count_res = user_repo.db.fetch_one(count_sql, tuple(params))
    total = count_res["total"] if count_res else 0

    return success_response(
        data=users,
        message="Users list retrieved successfully",
        page=page,
        limit=limit,
        total_items=total,
    )


@router.put("/users/{user_id}/status", summary="Deactivate / Reactivate Platform User")
def update_user_status(
    user_id: str,
    is_active: bool = Query(...),
    current_admin: Dict[str, Any] = Depends(require_admin),
):
    """Deactivates or reactivates a target platform user account."""
    user_repo = UserRepository()
    admin_service = AdminService()

    if str(current_admin.get("id")) == str(user_id):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Administrators cannot deactivate their own account.",
        )

    target_user = user_repo.get_by_id(user_id)
    if not target_user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User ID '{user_id}' not found.",
        )

    status_val = 1 if is_active else 0
    user_repo.update(user_id, {"is_active": status_val})

    action = "USER_REACTIVATED" if is_active else "USER_DEACTIVATED"
    admin_service.log_activity(
        admin_id=str(current_admin.get("id")),
        action=action,
        target_entity="users",
        target_id=user_id,
        details={"username": target_user.get("username")},
    )

    return success_response(
        data={"id": user_id, "username": target_user.get("username"), "is_active": status_val},
        message=f"User '{target_user.get('username')}' status updated to {'active' if is_active else 'inactive'}.",
    )


@router.get("/reviews", summary="Admin Review Moderation Queue")
def list_admin_reviews(
    page: int = Query(1, ge=1),
    limit: int = Query(20, ge=1, le=100),
    current_admin: Dict[str, Any] = Depends(require_admin),
):
    """Retrieves list of reviews for moderation."""
    rev_repo = ReviewRepository()
    offset = (page - 1) * limit

    sql = f"""
        SELECT r.*, u.username as author_username, m.title as movie_title
        FROM reviews r
        LEFT JOIN users u ON r.user_id = u.id
        LEFT JOIN movies m ON r.movie_id = m.id
        ORDER BY r.timestamp DESC
        LIMIT {int(limit)} OFFSET {int(offset)};
    """
    reviews = rev_repo.db.fetch_all(sql)
    total = rev_repo.count()
    return success_response(
        data=reviews,
        message="Reviews list retrieved successfully",
        page=page,
        limit=limit,
        total_items=total,
    )


@router.delete("/reviews/{review_id}", summary="Delete Inappropriate Review")
def delete_review(
    review_id: str,
    current_admin: Dict[str, Any] = Depends(require_admin),
):
    """Moderates and removes an inappropriate user review."""
    rev_repo = ReviewRepository()
    admin_service = AdminService()

    review = rev_repo.get_by_id(review_id)
    if not review:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Review ID '{review_id}' not found.",
        )

    rev_repo.delete(review_id)

    admin_service.log_activity(
        admin_id=str(current_admin.get("id")),
        action="DELETE_REVIEW",
        target_entity="reviews",
        target_id=review_id,
        details={"movie_id": review.get("movie_id"), "author": review.get("user_id")},
    )

    return success_response(data={"id": review_id}, message="Review deleted successfully")


@router.get("/communities", summary="Admin Community Moderation List")
def list_admin_communities(
    page: int = Query(1, ge=1),
    limit: int = Query(20, ge=1, le=100),
    current_admin: Dict[str, Any] = Depends(require_admin),
):
    """Retrieves communities for moderation overview."""
    comm_repo = CommunityRepository()
    offset = (page - 1) * limit
    communities = comm_repo.get_all(limit=limit, offset=offset)
    total = comm_repo.count()
    return success_response(
        data=communities,
        message="Communities retrieved successfully",
        page=page,
        limit=limit,
        total_items=total,
    )


@router.get("/reports", summary="Admin Moderation Content Reports")
def list_content_reports(
    current_admin: Dict[str, Any] = Depends(require_admin),
):
    """Retrieves user submitted content reports for review."""
    db = default_db_manager
    reports = db.fetch_all("SELECT * FROM content_reports ORDER BY created_at DESC LIMIT 50;")
    return success_response(data=reports, message="Content reports retrieved successfully")


@router.get("/analytics", summary="Full Admin System Analytics Metrics")
def get_admin_analytics(current_admin: Dict[str, Any] = Depends(require_admin)):
    """Retrieves system database metrics and platform analytics for admin visualization."""
    admin_service = AdminService()
    data = admin_service.get_system_analytics()
    return success_response(data=data, message="Admin analytics retrieved successfully")


@router.get("/logs", summary="Admin Activity Audit Trail Logs")
def get_admin_logs(
    limit: int = Query(50, ge=1, le=200),
    offset: int = Query(0, ge=0),
    current_admin: Dict[str, Any] = Depends(require_admin),
):
    """Retrieves chronological admin audit log entries."""
    admin_service = AdminService()
    logs = admin_service.get_activity_logs(limit=limit, offset=offset)
    return success_response(data=logs, message="Admin logs retrieved successfully")
