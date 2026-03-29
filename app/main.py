from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from app.database import Base, engine
from app.enums import ErrorCode, ResponseStatus
from app.response import ApiResponse, ErrorDetail
from app.routers import employees as employees_router, metrics as metrics_router

import app.models  # noqa: F401 — registers all models with Base.metadata

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Salary Management API",
    description="API for employee management, salary calculations, and salary metrics",
    version="1.0.0",
)

app.include_router(employees_router.router)
app.include_router(metrics_router.router)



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

