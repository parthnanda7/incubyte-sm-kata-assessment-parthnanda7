from sqlalchemy.orm import Session

from app.models.employee import Employee
from app.schemas.employee import EmployeeCreate, EmployeeUpdate

def create_employee(db: Session, data: EmployeeCreate) -> Employee:
    employee = Employee(
        full_name=data.full_name,
        job_title=data.job_title,
        country=data.country,
        salary=data.salary,
    )
    db.add(employee)
    db.commit()
    db.refresh(employee)
    return employee


def get_employee_by_id(db: Session, employee_id: str) -> Employee | None:
    return db.query(Employee).filter(Employee.id == employee_id).first()


def list_employees(db: Session) -> list[Employee]:
    return db.query(Employee).all()

def update_employee(db: Session, employee_id: str, data: EmployeeUpdate) -> Employee | None:
    employee = get_employee_by_id(db, employee_id)
    if employee is None:
        return None
    updates = data.model_dump(exclude_unset=True)
    for field, value in updates.items():
        setattr(employee, field, value)
    db.commit()
    db.refresh(employee)
    return employee


def delete_employee(db: Session, employee_id: str) -> bool:
    employee = get_employee_by_id(db, employee_id)
    if employee is None:
        return False
    db.delete(employee)
    db.commit()
    return True