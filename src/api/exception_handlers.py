"""Custom exception handlers for FastAPI returning standardized error envelopes."""

from fastapi import Request, HTTPException, status
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError

from src.api.schemas.common_schema import error_response


async def http_exception_handler(request: Request, exc: Exception) -> JSONResponse:
    """Handles HTTPExceptions with standardized error envelope."""
    detail = getattr(exc, "detail", str(exc))
    status_code = getattr(exc, "status_code", status.HTTP_500_INTERNAL_SERVER_ERROR)
    payload = error_response(error_message=str(detail))
    return JSONResponse(status_code=status_code, content=payload)


async def validation_exception_handler(request: Request, exc: Exception) -> JSONResponse:
    """Handles Pydantic request validation errors."""
    errors: list = getattr(exc, "errors", lambda: [])()
    error_msg = f"Validation Error: {errors[0]['msg']} at {errors[0]['loc']}" if errors else "Invalid request payload"
    payload = error_response(error_message=error_msg, data={"validation_errors": errors})
    return JSONResponse(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, content=payload)


async def generic_exception_handler(request: Request, exc: Exception) -> JSONResponse:
    """Handles unexpected server exceptions."""
    payload = error_response(error_message=f"Internal Server Error: {str(exc)}")
    return JSONResponse(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, content=payload)
