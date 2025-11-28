"""
Custom middleware for request tracking, logging, and monitoring
自定义中间件：请求追踪、日志记录、性能监控
"""
import time
import uuid
from typing import Callable
from fastapi import Request, Response
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.types import ASGIApp

from app.core.logging import (
    get_logger,
    set_request_context,
    clear_request_context,
    log_access,
)

logger = get_logger(__name__)


class RequestTrackingMiddleware(BaseHTTPMiddleware):
    """
    Request tracking middleware

    Features:
    - Generate unique request_id for each request
    - Set request context (request_id, user_id, org_id) for logging
    - Track request duration
    - Log all HTTP access
    - Add request_id to response headers
    """

    def __init__(self, app: ASGIApp):
        super().__init__(app)

    async def dispatch(self, request: Request, call_next: Callable) -> Response:
        # Generate or extract request ID
        request_id = request.headers.get("X-Request-ID") or str(uuid.uuid4())

        # Set request context for logging
        set_request_context(request_id=request_id)

        # Track request start time
        start_time = time.time()

        try:
            # Process request
            response = await call_next(request)

            # Calculate duration
            duration_ms = (time.time() - start_time) * 1000

            # Extract user_id from request state (set by auth dependency)
            user_id = getattr(request.state, "user_id", None)

            # Log access
            log_access(
                method=request.method,
                path=str(request.url.path),
                status_code=response.status_code,
                duration_ms=duration_ms,
                user_id=user_id,
            )

            # Add request_id to response headers
            response.headers["X-Request-ID"] = request_id
            response.headers["X-Process-Time"] = f"{duration_ms:.2f}ms"

            return response

        except Exception as exc:
            # Log error with request context
            duration_ms = (time.time() - start_time) * 1000
            logger.error(
                f"Request failed: {request.method} {request.url.path} | "
                f"Duration: {duration_ms:.2f}ms | Error: {str(exc)}"
            )
            raise

        finally:
            # Clear request context
            clear_request_context()


class TrustedHostMiddleware(BaseHTTPMiddleware):
    """
    Trusted host middleware

    Validates that requests come from allowed hosts
    Useful for production environments
    """

    def __init__(self, app: ASGIApp, allowed_hosts: list[str] = None):
        super().__init__(app)
        self.allowed_hosts = allowed_hosts or ["*"]

    async def dispatch(self, request: Request, call_next: Callable) -> Response:
        # Skip validation if wildcard is allowed
        if "*" in self.allowed_hosts:
            return await call_next(request)

        # Get host from request
        host = request.headers.get("host", "").split(":")[0]

        # Validate host
        if host not in self.allowed_hosts:
            logger.warning(f"Untrusted host: {host} | Path: {request.url.path}")
            return Response(
                content="Untrusted host",
                status_code=400,
            )

        return await call_next(request)


class SecurityHeadersMiddleware(BaseHTTPMiddleware):
    """
    Security headers middleware

    Adds common security headers to all responses
    """

    def __init__(self, app: ASGIApp):
        super().__init__(app)

    async def dispatch(self, request: Request, call_next: Callable) -> Response:
        response = await call_next(request)

        # Add security headers
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "DENY"
        response.headers["X-XSS-Protection"] = "1; mode=block"
        response.headers["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains"

        return response


class RateLimitMiddleware(BaseHTTPMiddleware):
    """
    Simple rate limiting middleware

    TODO: Implement proper rate limiting with Redis
    For now, this is a placeholder
    """

    def __init__(self, app: ASGIApp, max_requests: int = 100):
        super().__init__(app)
        self.max_requests = max_requests

    async def dispatch(self, request: Request, call_next: Callable) -> Response:
        # TODO: Implement rate limiting logic
        # This would typically use Redis to track request counts per IP/user
        return await call_next(request)


def setup_middlewares(app):
    """
    Setup all custom middlewares

    Usage:
        from app.core.middleware import setup_middlewares

        app = FastAPI()
        setup_middlewares(app)
    """
    # Request tracking (should be first)
    app.add_middleware(RequestTrackingMiddleware)

    # Security headers
    app.add_middleware(SecurityHeadersMiddleware)

    # Trusted hosts (production only)
    from app.core.config import settings

    if settings.environment == "production":
        # Parse allowed hosts from config if needed
        allowed_hosts = ["*"]  # TODO: Configure from settings
        app.add_middleware(TrustedHostMiddleware, allowed_hosts=allowed_hosts)

    logger.info("Middlewares configured")
