"""FastAPI main application entry point for CineVerse REST API backend service."""

from fastapi import FastAPI, HTTPException
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware

from src.api.config import settings
from src.api.middleware import LoggingAndTimingMiddleware
from src.api.exception_handlers import (
    http_exception_handler,
    validation_exception_handler,
    generic_exception_handler,
)
from src.api.routers import all_routers
from src.database.migrations import MigrationManager
from src.database.database_manager import default_db_manager


def create_app() -> FastAPI:
    """Instantiates and configures the FastAPI application."""
    # Ensure database schema migrations are applied on API startup
    try:
        MigrationManager(default_db_manager).run_migrations()
    except Exception as e:
        print(f"Warning: Could not run migrations on app creation: {e}")

    app = FastAPI(
        title=settings.PROJECT_NAME,
        description="Production-grade RESTful API backend service for CineVerse - The Social Network for Movie Lovers.",
        version=settings.VERSION,
        docs_url="/docs",
        redoc_url="/redoc",
        openapi_url=f"{settings.API_V1_PREFIX}/openapi.json",
    )

    # 1. CORS Middleware
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # 2. Custom Logging & Execution Timing Middleware
    app.add_middleware(LoggingAndTimingMiddleware)

    # 3. Custom Exception Handlers
    app.add_exception_handler(HTTPException, http_exception_handler)
    app.add_exception_handler(RequestValidationError, validation_exception_handler)
    app.add_exception_handler(Exception, generic_exception_handler)

    # 4. Include All API Routers under /api/v1
    for router in all_routers:
        app.include_router(router, prefix=settings.API_V1_PREFIX)

    return app


app = create_app()
