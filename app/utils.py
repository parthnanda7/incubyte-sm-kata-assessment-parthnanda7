"""Shared utility functions and validators for the app."""

def strip_and_require_non_empty(value: str) -> str:
    """Strip whitespace and require non-empty string."""
    if isinstance(value, str):
        stripped = value.strip()
        if not stripped:
            raise ValueError("Field cannot be empty or whitespace only")
        return stripped
    return value
