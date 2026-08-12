"""FastAPI Middleware for request logging, execution timing, and CORS handling."""

import time
from pathlib import Path
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import Response

from src.utilities.logger import setup_logger

api_log_file = Path("logs/api.log")
api_logger = setup_logger("api_logger", log_file=api_log_file)


class LoggingAndTimingMiddleware(BaseHTTPMiddleware):
    """Middleware for measuring execution time and logging HTTP requests in structured format to logs/api.log."""

    async def dispatch(self, request: Request, call_next) -> Response:
        start_time = time.time()
        
        response = await call_next(request)
        
        process_time_ms = (time.time() - start_time) * 1000.0
        response.headers["X-Process-Time-Ms"] = f"{process_time_ms:.2f}"
        response.headers["X-Frame-Options"] = "DENY"
        response.headers["X-Content-Type-Options"] = "nosniff"

        # Extract user_id from path if present (e.g. /recommendations/u1)
        path_parts = [p for p in request.url.path.split("/") if p]
        user_id_str = path_parts[-1] if len(path_parts) > 1 and path_parts[-1].startswith("u") else "anonymous"

        log_msg = f"{request.method} {request.url.path} | status={response.status_code} | user_id={user_id_str} | latency={process_time_ms:.1f}ms | model=hybrid_v3"
        api_logger.info(log_msg)

        return response
