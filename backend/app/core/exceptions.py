"""
Custom exceptions and exception handlers
自定义异常和异常处理器
"""
from typing import Optional, Any
from fastapi import Request, status
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.core.logging import get_logger, get_request_id
from app.core.response import error

logger = get_logger(__name__)


class BaseAPIException(Exception):
    """
    Base API exception class

    All custom exceptions should inherit from this class
    """

    def __init__(
        self,
        message: str = "Internal server error",
        code: int = -1,
        status_code: int = status.HTTP_500_INTERNAL_SERVER_ERROR,
        data: Optional[Any] = None,
    ):
        self.message = message
        self.code = code
        self.status_code = status_code
        self.data = data
        super().__init__(self.message)


class NotFoundException(BaseAPIException):
    """Resource not found exception"""

    def __init__(self, message: str = "Resource not found", data: Optional[Any] = None):
        super().__init__(
            message=message,
            code=404,
            status_code=status.HTTP_404_NOT_FOUND,
            data=data,
        )


class BadRequestException(BaseAPIException):
    """Bad request exception"""

    def __init__(self, message: str = "Bad request", data: Optional[Any] = None):
        super().__init__(
            message=message,
            code=400,
            status_code=status.HTTP_400_BAD_REQUEST,
            data=data,
        )


class UnauthorizedException(BaseAPIException):
    """Unauthorized exception"""

    def __init__(self, message: str = "Unauthorized", data: Optional[Any] = None):
        super().__init__(
            message=message,
            code=401,
            status_code=status.HTTP_401_UNAUTHORIZED,
            data=data,
        )


class ForbiddenException(BaseAPIException):
    """Forbidden exception"""

    def __init__(self, message: str = "Forbidden", data: Optional[Any] = None):
        super().__init__(
            message=message,
            code=403,
            status_code=status.HTTP_403_FORBIDDEN,
            data=data,
        )


class ConflictException(BaseAPIException):
    """Conflict exception (e.g., duplicate resource)"""

    def __init__(self, message: str = "Resource already exists", data: Optional[Any] = None):
        super().__init__(
            message=message,
            code=409,
            status_code=status.HTTP_409_CONFLICT,
            data=data,
        )


class ValidationException(BaseAPIException):
    """Validation exception"""

    def __init__(self, message: str = "Validation failed", data: Optional[Any] = None):
        super().__init__(
            message=message,
            code=422,
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            data=data,
        )


class DatabaseException(BaseAPIException):
    """Database operation exception"""

    def __init__(self, message: str = "Database error", data: Optional[Any] = None):
        super().__init__(
            message=message,
            code=500,
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            data=data,
        )


class ExternalServiceException(BaseAPIException):
    """External service call exception"""

    def __init__(self, message: str = "External service error", data: Optional[Any] = None):
        super().__init__(
            message=message,
            code=502,
            status_code=status.HTTP_502_BAD_GATEWAY,
            data=data,
        )


# Exception handlers


async def base_api_exception_handler(request: Request, exc: BaseAPIException):
    """
    Handler for custom API exceptions

    Returns unified error response with trace_id
    """
    logger.error(
        f"API Exception: {exc.message} | Code: {exc.code} | "
        f"Path: {request.url.path} | Trace ID: {get_request_id()}"
    )

    return JSONResponse(
        status_code=exc.status_code,
        content=error(
            message=exc.message,
            code=exc.code,
            data=exc.data,
        ),
    )


async def http_exception_handler(request: Request, exc: StarletteHTTPException):
    """
    Handler for HTTP exceptions

    Converts HTTPException to unified error response
    """
    logger.warning(
        f"HTTP Exception: {exc.detail} | Status: {exc.status_code} | "
        f"Path: {request.url.path} | Trace ID: {get_request_id()}"
    )

    return JSONResponse(
        status_code=exc.status_code,
        content=error(
            message=str(exc.detail),
            code=exc.status_code,
        ),
    )


async def validation_exception_handler(request: Request, exc: RequestValidationError):
    """
    Handler for request validation errors

    Formats validation errors into user-friendly messages
    """
    errors = []
    for error_detail in exc.errors():
        field = " -> ".join(str(loc) for loc in error_detail["loc"])
        message = error_detail["msg"]
        errors.append(f"{field}: {message}")

    error_message = "; ".join(errors)

    logger.warning(
        f"Validation Error: {error_message} | Path: {request.url.path} | "
        f"Trace ID: {get_request_id()}"
    )

    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content=error(
            message="Validation failed",
            code=422,
            data={"errors": errors},
        ),
    )


async def general_exception_handler(request: Request, exc: Exception):
    """
    Handler for unhandled exceptions

    Catches all unhandled exceptions and returns 500 error
    """
    trace_id = get_request_id()

    logger.exception(
        f"Unhandled Exception: {str(exc)} | Path: {request.url.path} | "
        f"Trace ID: {trace_id}",
        exc_info=exc,
    )

    # Don't expose internal error details in production
    from app.core.config import settings

    if settings.debug:
        detail = str(exc)
    else:
        detail = "Internal server error. Please contact support with trace ID."

    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content=error(
            message=detail,
            code=500,
            data={"trace_id": trace_id} if not settings.debug else None,
        ),
    )


def register_exception_handlers(app):
    """
    Register all exception handlers to FastAPI app

    Usage:
        from app.core.exceptions import register_exception_handlers

        app = FastAPI()
        register_exception_handlers(app)
    """
    app.add_exception_handler(BaseAPIException, base_api_exception_handler)
    app.add_exception_handler(StarletteHTTPException, http_exception_handler)
    app.add_exception_handler(RequestValidationError, validation_exception_handler)
    app.add_exception_handler(Exception, general_exception_handler)

    logger.info("Exception handlers registered")
