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
    """Middleware for measuring execution time and logging HTTP requests to logs/api.log."""

    async def dispatch(self, request: Request, call_next) -> Response:
        start_time = time.time()
        
        response = await call_next(request)
        
        process_time_ms = (time.time() - start_time) * 1000.0
        response.headers["X-Process-Time-Ms"] = f"{process_time_ms:.2f}"

        client_host = request.client.host if request.client else "unknown"
        user_agent = request.headers.get("user-agent", "unknown")
        
        log_msg = f"{request.method} {request.url.path} | Status: {response.status_code} | Duration: {process_time_ms:.2f}ms | Client: {client_host}"
        api_logger.info(log_msg)

        return response
