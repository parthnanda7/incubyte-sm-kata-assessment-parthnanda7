from typing import Generic, TypeVar

from pydantic import BaseModel

from app.enums import ErrorCode, ResponseStatus

T = TypeVar("T")


class ErrorDetail(BaseModel):
    """Structured error payload returned on failure responses."""

    code: ErrorCode
    message: str


class ApiResponse(BaseModel, Generic[T]):
    """
    Standardized API response envelope used across all endpoints.

    Success example:
        { "status": "success", "data": { ... }, "error": null }

    Error example:
        { "status": "error", "data": null, "error": { "code": "...", "message": "..." } }
    """

    status: ResponseStatus
    data: T | None = None
    error: ErrorDetail | None = None


def success_response(data: T) -> ApiResponse[T]:
    """Helper to construct a success ApiResponse."""
    return ApiResponse(status=ResponseStatus.SUCCESS, data=data)


def error_response(code: ErrorCode, message: str) -> ApiResponse[None]:
    """Helper to construct an error ApiResponse."""
    return ApiResponse(
        status=ResponseStatus.ERROR,
        error=ErrorDetail(code=code, message=message),
    )
