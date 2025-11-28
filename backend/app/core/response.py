"""
Unified API response format
统一 API 返回格式
"""
from typing import Any, Optional, Generic, TypeVar
from pydantic import BaseModel, Field

from app.core.logging import get_request_id

T = TypeVar("T")


class ApiResponse(BaseModel, Generic[T]):
    """
    Unified API response format

    Example:
        {
            "code": 0,
            "message": "ok",
            "data": {...},
            "trace_id": "uuid"
        }
    """

    code: int = Field(default=0, description="Response code (0=success, others=error)")
    message: str = Field(default="ok", description="Response message")
    data: Optional[T] = Field(default=None, description="Response data")
    trace_id: Optional[str] = Field(default=None, description="Request trace ID for debugging")

    class Config:
        json_schema_extra = {
            "example": {
                "code": 0,
                "message": "ok",
                "data": {"result": "example"},
                "trace_id": "550e8400-e29b-41d4-a716-446655440000",
            }
        }


def success(
    data: Any = None,
    message: str = "ok",
    code: int = 0,
) -> dict:
    """
    Return success response

    Args:
        data: Response data
        message: Success message
        code: Success code (default: 0)

    Returns:
        Unified success response dict

    Example:
        return success(data={"user": user_data})
        return success(message="Operation completed")
    """
    return {
        "code": code,
        "message": message,
        "data": data,
        "trace_id": get_request_id(),
    }


def error(
    message: str = "error",
    code: int = -1,
    data: Any = None,
) -> dict:
    """
    Return error response

    Args:
        message: Error message
        code: Error code (default: -1)
        data: Additional error data

    Returns:
        Unified error response dict

    Example:
        return error(message="User not found", code=404)
    """
    return {
        "code": code,
        "message": message,
        "data": data,
        "trace_id": get_request_id(),
    }


class PageResult(BaseModel, Generic[T]):
    """
    Pagination response format

    Example:
        {
            "total": 100,
            "page": 1,
            "page_size": 20,
            "items": [...]
        }
    """

    total: int = Field(description="Total number of items")
    page: int = Field(description="Current page number (1-based)")
    page_size: int = Field(description="Items per page")
    items: list[T] = Field(description="List of items")

    @property
    def total_pages(self) -> int:
        """Calculate total number of pages"""
        return (self.total + self.page_size - 1) // self.page_size

    class Config:
        json_schema_extra = {
            "example": {
                "total": 100,
                "page": 1,
                "page_size": 20,
                "items": [],
            }
        }


def paginated_success(
    items: list,
    total: int,
    page: int,
    page_size: int,
    message: str = "ok",
) -> dict:
    """
    Return paginated success response

    Args:
        items: List of items
        total: Total number of items
        page: Current page number
        page_size: Items per page
        message: Success message

    Returns:
        Unified paginated response

    Example:
        return paginated_success(
            items=users,
            total=100,
            page=1,
            page_size=20
        )
    """
    return success(
        data=PageResult(
            total=total,
            page=page,
            page_size=page_size,
            items=items,
        ).model_dump(),
        message=message,
    )
