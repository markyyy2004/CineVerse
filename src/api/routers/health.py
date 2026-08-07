"""Health check endpoint router."""

from fastapi import APIRouter, Depends
from src.database.database_manager import DatabaseManager, default_db_manager
from src.api.schemas.common_schema import success_response

router = APIRouter(prefix="/health", tags=["Health Check"])


@router.get("", summary="Application & Database Health Check")
def health_check(db: DatabaseManager = Depends(lambda: default_db_manager)):
    """Health check endpoint verifying system status and database connectivity."""
    db_alive = db.health_check()
    health_data = {
        "status": "healthy" if db_alive else "unhealthy",
        "database": "connected" if db_alive else "disconnected",
        "version": "1.0.0",
    }
    return success_response(data=health_data, message="System status check")
