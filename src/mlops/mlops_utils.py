"""MLOps utility functions, status enums, and timing decorators."""

import time
from enum import Enum
from functools import wraps
from typing import Any, Callable

from src.mlops.logger import mlops_logger


class ModelStage(str, Enum):
    """Model lifecycle stage tags."""
    EXPERIMENTAL = "Experimental"
    STAGING = "Staging"
    PRODUCTION = "Production"
    ARCHIVED = "Archived"


def mlops_timer(func: Callable[..., Any]) -> Callable[..., Any]:
    """Decorator to measure and log MLOps execution duration."""

    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        start_time = time.time()
        result = func(*args, **kwargs)
        elapsed_ms = (time.time() - start_time) * 1000.0
        mlops_logger.info(f"Executed {func.__name__} in {elapsed_ms:.2f} ms")
        return result

    return wrapper
