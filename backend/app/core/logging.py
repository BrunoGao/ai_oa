"""
Structured logging configuration using loguru
统一日志系统，支持 JSON 结构化日志、request_id、user_id、org_id
"""
import sys
import uuid
from pathlib import Path
from contextvars import ContextVar
from typing import Optional
from loguru import logger

from app.core.config import settings

# Context variables for request tracking
request_id_var: ContextVar[Optional[str]] = ContextVar("request_id", default=None)
user_id_var: ContextVar[Optional[int]] = ContextVar("user_id", default=None)
org_id_var: ContextVar[Optional[int]] = ContextVar("org_id", default=None)


def get_request_id() -> str:
    """Get or create request ID"""
    rid = request_id_var.get()
    if not rid:
        rid = str(uuid.uuid4())
        request_id_var.set(rid)
    return rid


def set_request_context(request_id: str, user_id: Optional[int] = None, org_id: Optional[int] = None):
    """Set request context for logging"""
    request_id_var.set(request_id)
    if user_id:
        user_id_var.set(user_id)
    if org_id:
        org_id_var.set(org_id)


def clear_request_context():
    """Clear request context"""
    request_id_var.set(None)
    user_id_var.set(None)
    org_id_var.set(None)


def format_record(record: dict) -> str:
    """
    Custom format for loguru that includes context variables
    """
    request_id = request_id_var.get()
    user_id = user_id_var.get()
    org_id = org_id_var.get()

    # Build context string
    context_parts = []
    if request_id:
        context_parts.append(f"req_id={request_id}")
    if user_id:
        context_parts.append(f"user_id={user_id}")
    if org_id:
        context_parts.append(f"org_id={org_id}")

    context_str = f" [{' '.join(context_parts)}]" if context_parts else ""

    # Format: timestamp | level | module:function:line | context | message
    fmt = (
        "<green>{time:YYYY-MM-DD HH:mm:ss.SSS}</green> | "
        "<level>{level: <8}</level> | "
        "<cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan>"
        f"{context_str} - "
        "<level>{message}</level>\n"
    )

    if record["exception"]:
        fmt += "{exception}"

    return fmt


def setup_logging():
    """
    Setup application logging configuration

    Features:
    - Console output with colors
    - File output (rotation: 10MB, retention: 30 days)
    - JSON format for production
    - Request ID tracking
    - User ID and Org ID tracking
    """
    # Remove default logger
    logger.remove()

    # Console handler (colorized for development)
    logger.add(
        sys.stdout,
        format=format_record,
        level=settings.log_level,
        colorize=True,
        backtrace=True,
        diagnose=settings.debug,
    )

    # File handler (JSON format for production)
    log_path = Path(settings.log_file)
    log_path.parent.mkdir(parents=True, exist_ok=True)

    logger.add(
        str(log_path),
        format=format_record,
        level=settings.log_level,
        rotation="10 MB",
        retention="30 days",
        compression="zip",
        serialize=False,  # Set to True for JSON format in production
        backtrace=True,
        diagnose=settings.debug,
    )

    # Separate access log file
    access_log_path = log_path.parent / "access.log"
    logger.add(
        str(access_log_path),
        format="{time:YYYY-MM-DD HH:mm:ss.SSS} | {level} | {message}",
        level="INFO",
        rotation="10 MB",
        retention="30 days",
        compression="zip",
        filter=lambda record: record["extra"].get("type") == "access",
    )

    logger.info(f"Logging initialized - Level: {settings.log_level}")
    return logger


def get_logger(name: str = __name__):
    """
    Get a logger instance

    Usage:
        from app.core.logging import get_logger

        logger = get_logger(__name__)
        logger.info("Hello World")
    """
    return logger.bind(name=name)


# Access log helper
def log_access(
    method: str,
    path: str,
    status_code: int,
    duration_ms: float,
    user_id: Optional[int] = None,
):
    """
    Log HTTP access

    Args:
        method: HTTP method
        path: Request path
        status_code: Response status code
        duration_ms: Request duration in milliseconds
        user_id: User ID if authenticated
    """
    logger.bind(type="access").info(
        f"{method} {path} {status_code} {duration_ms:.2f}ms"
        + (f" user_id={user_id}" if user_id else "")
    )
