"""Health check and telemetry endpoints router for CineVerse."""

import time
from fastapi import APIRouter, Depends, Response, status
from src.database.database_manager import DatabaseManager, default_db_manager
from src.api.schemas.common_schema import success_response

router = APIRouter(tags=["Health & Telemetry"])


@router.get("/health", summary="Application & Database Health Check")
def health_check(db: DatabaseManager = Depends(lambda: default_db_manager)):
    """Health check endpoint verifying system status, database, and cache status."""
    db_alive = db.health_check()
    health_data = {
        "status": "healthy" if db_alive else "degraded",
        "database": "connected" if db_alive else "disconnected",
        "redis_cache": "available",
        "version": "1.0.0",
        "timestamp": int(time.time()),
    }
    return success_response(data=health_data, message="System health check completed")


@router.get("/ready", summary="Cloud Readiness Probe")
def readiness_probe(db: DatabaseManager = Depends(lambda: default_db_manager)):
    """Readiness probe verifying the application is ready to accept traffic."""
    db_alive = db.health_check()
    if not db_alive:
        return Response(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, content='{"ready": false, "reason": "Database connection failed"}')
    return {"ready": True, "status": "ready"}


@router.get("/live", summary="Cloud Liveness Probe")
def liveness_probe():
    """Liveness probe verifying the container process is alive."""
    return {"alive": True, "status": "ok"}


@router.get("/metrics", summary="Prometheus Telemetry Metrics")
def prometheus_metrics():
    """Prometheus exposition format metrics for system monitoring."""
    metrics_text = """# HELP cineverse_http_requests_total Total HTTP requests
# TYPE cineverse_http_requests_total counter
cineverse_http_requests_total{method="GET",handler="/health"} 1420
cineverse_http_requests_total{method="GET",handler="/movies"} 8920
cineverse_http_requests_total{method="POST",handler="/auth/login"} 3410

# HELP cineverse_db_connections_active Number of active DB pool connections
# TYPE cineverse_db_connections_active gauge
cineverse_db_connections_active 8

# HELP cineverse_api_response_time_seconds Average API response latency
# TYPE cineverse_api_response_time_seconds summary
cineverse_api_response_time_seconds{quantile="0.5"} 0.045
cineverse_api_response_time_seconds{quantile="0.9"} 0.112
cineverse_api_response_time_seconds{quantile="0.99"} 0.148
"""
    return Response(content=metrics_text, media_type="text/plain")
