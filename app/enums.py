from enum import Enum


class ResponseStatus(str, Enum):
    """Enum representing the top-level outcome of an API response."""

    SUCCESS = "success"
    ERROR = "error"


class ErrorCode(str, Enum):
    """
    Machine-readable error codes with their default human-readable messages.
    Add a new error here — code and message stay together, always in sync.

    Usage:
        ErrorCode.VALIDATION_ERROR.message()
        # -> "Request validation failed"
    """

    def __new__(cls, code: str, message_template: str):
        obj = str.__new__(cls, code)
        obj._value_ = code
        obj._message_template = message_template
        return obj

    def message(self, **kwargs) -> str:
        """Return the formatted human-readable message for this error code."""
        return self._message_template.format(**kwargs)

    # Employee errors
    EMPLOYEE_NOT_FOUND = ("EMPLOYEE_NOT_FOUND", "Employee with id {employee_id} not found")

    # Generic errors
    VALIDATION_ERROR = ("VALIDATION_ERROR", "Request validation failed")
    INTERNAL_SERVER_ERROR = ("INTERNAL_SERVER_ERROR", "An unexpected internal server error occurred")
    DATABASE_ERROR = ("DATABASE_ERROR", "A database error occurred")

    # Metrics errors
    NO_METRICS_FOUND_FOR_THE_COUNTRY = (
        "NO_METRICS_FOUND_FOR_THE_COUNTRY",
        "No metrics found for the country"
    )
    NO_METRICS_FOUND_FOR_THE_JOB_TITLE = (
        "NO_METRICS_FOUND_FOR_THE_JOB_TITLE",
        "No metrics found for the job title"
    )
