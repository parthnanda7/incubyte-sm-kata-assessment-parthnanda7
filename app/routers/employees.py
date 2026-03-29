from uuid import UUID

from fastapi import APIRouter, Depends, status
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session

from app.database import get_db
from app.enums import ErrorCode
from app.response import ApiResponse, error_response, success_response
from app.schemas.employee import EmployeeCreate, EmployeeResponse, EmployeeUpdate
from app.schemas.salary import SalaryCalculationResponse
from app.services import employee as employee_service
from app.services import salary as salary_service

router = APIRouter(prefix="/employees", tags=["employees"])


@router.post("/", response_model=ApiResponse[EmployeeResponse], status_code=status.HTTP_201_CREATED)
def create_employee(data: EmployeeCreate, db: Session = Depends(get_db)) -> ApiResponse[EmployeeResponse]:
    employee = employee_service.create_employee(db, data)
    return success_response(EmployeeResponse.model_validate(employee))


@router.get("/", response_model=ApiResponse[list[EmployeeResponse]])
def list_employees(db: Session = Depends(get_db)) -> ApiResponse[list[EmployeeResponse]]:
    employees = employee_service.list_employees(db)
    return success_response([EmployeeResponse.model_validate(e) for e in employees])


@router.get("/{employee_id}", response_model=ApiResponse[EmployeeResponse])
def get_employee(employee_id: UUID, db: Session = Depends(get_db)):
    employee = employee_service.get_employee_by_id(db, str(employee_id))
    if employee is None:
        return JSONResponse(
            status_code=status.HTTP_404_NOT_FOUND,
            content=error_response(
                ErrorCode.EMPLOYEE_NOT_FOUND,
                ErrorCode.EMPLOYEE_NOT_FOUND.message(employee_id=str(employee_id)),
            ).model_dump(),
        )
    return success_response(EmployeeResponse.model_validate(employee))

@router.get("/{employee_id}/salary", response_model=ApiResponse[SalaryCalculationResponse])
def get_salary(employee_id: UUID, db: Session = Depends(get_db)):
    employee = employee_service.get_employee_by_id(db, str(employee_id))
    if employee is None:
        return JSONResponse(
            status_code=status.HTTP_404_NOT_FOUND,
            content=error_response(
                ErrorCode.EMPLOYEE_NOT_FOUND,
                ErrorCode.EMPLOYEE_NOT_FOUND.message(employee_id=str(employee_id)),
            ).model_dump(),
        )
    return success_response(SalaryCalculationResponse(**salary_service.calculate_salary(employee)))


@router.put("/{employee_id}", response_model=ApiResponse[EmployeeResponse])
def update_employee(employee_id: UUID, data: EmployeeUpdate, db: Session = Depends(get_db)):
    employee = employee_service.update_employee(db, str(employee_id), data)
    if employee is None:
        return JSONResponse(
            status_code=status.HTTP_404_NOT_FOUND,
            content=error_response(
                ErrorCode.EMPLOYEE_NOT_FOUND,
                ErrorCode.EMPLOYEE_NOT_FOUND.message(employee_id=str(employee_id)),
            ).model_dump(),
        )
    return success_response(EmployeeResponse.model_validate(employee))


@router.delete("/{employee_id}", response_model=ApiResponse[None])
def delete_employee(employee_id: UUID, db: Session = Depends(get_db)):
    deleted = employee_service.delete_employee(db, str(employee_id))
    if not deleted:
        return JSONResponse(
            status_code=status.HTTP_404_NOT_FOUND,
            content=error_response(
                ErrorCode.EMPLOYEE_NOT_FOUND,
                ErrorCode.EMPLOYEE_NOT_FOUND.message(employee_id=str(employee_id)),
            ).model_dump(),
        )
    return success_response(None)