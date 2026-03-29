from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from app.enums import ErrorCode, ResponseStatus
from app.response import ApiResponse, ErrorDetail

app = FastAPI(
    title="Salary Management API",
    description="API for employee management, salary calculations, and salary metrics",
    version="1.0.0",
)


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(
    request: Request, exc: RequestValidationError
) -> JSONResponse:
    """Return validation errors in the standard ApiResponse envelope."""
    messages = [
        f"{' -> '.join(str(l) for l in err['loc'])}: {err['msg']}"
        for err in exc.errors()
    ]
    body = ApiResponse(
        status=ResponseStatus.ERROR,
        error=ErrorDetail(
            code=ErrorCode.VALIDATION_ERROR,
            message="; ".join(messages),
        ),
    )
    return JSONResponse(status_code=422, content=body.model_dump())


@app.get("/", tags=["health"], response_model=ApiResponse[dict])
def health_check():
    """Health check endpoint to verify the API is running."""
    return ApiResponse(
        status=ResponseStatus.SUCCESS,
        data={"message": "Salary Management API is running"},
    )

