from fastapi import APIRouter, Depends, status
from fastapi.responses import JSONResponse
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session
from app.database import get_db
from app.enums import ErrorCode
from app.response import error_response, success_response
from app.services import metrics as metrics_service

router = APIRouter(prefix="/metrics", tags=["metrics"])

@router.get("/country/{country}")
def country_metrics(country: str, db: Session = Depends(get_db)):
    try:
        data = metrics_service.get_country_metrics(db, country)
        if not data:
            return JSONResponse(
                status_code=status.HTTP_404_NOT_FOUND,
                content=error_response(
                    ErrorCode.NO_METRICS_FOUND_FOR_THE_COUNTRY,
                    ErrorCode.NO_METRICS_FOUND_FOR_THE_COUNTRY.message()
                ).model_dump(),
            )
        return success_response(data)
    except SQLAlchemyError as e:
        return JSONResponse(
            status_code=500,
            content=error_response(
                ErrorCode.DATABASE_ERROR,
                str(e)
            ).model_dump(),
        )
    except Exception as e:
        return JSONResponse(
            status_code=500,
            content=error_response(
                ErrorCode.INTERNAL_SERVER_ERROR,
                str(e)
            ).model_dump(),
        )

@router.get("/job/{job_title}")
def job_title_metrics(job_title: str, db: Session = Depends(get_db)):
    try:
        data = metrics_service.get_job_title_metrics(db, job_title)
        if not data:
            return JSONResponse(
                status_code=status.HTTP_404_NOT_FOUND,
                content=error_response(
                    ErrorCode.NO_METRICS_FOUND_FOR_THE_JOB_TITLE,
                    ErrorCode.NO_METRICS_FOUND_FOR_THE_JOB_TITLE.message()
                ).model_dump(),
            )
        return success_response(data)
    except SQLAlchemyError as e:
        return JSONResponse(
            status_code=500,
            content=error_response(
                ErrorCode.DATABASE_ERROR,
                str(e)
            ).model_dump(),
        )
    except Exception as e:
        return JSONResponse(
            status_code=500,
            content=error_response(
                ErrorCode.INTERNAL_SERVER_ERROR,
                str(e)
            ).model_dump(),
        )
