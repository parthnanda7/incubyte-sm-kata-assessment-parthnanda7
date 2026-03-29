from pydantic import BaseModel


class SalaryCalculationResponse(BaseModel):
    employee_id: str
    gross_salary: float
    tds: float
    net_salary: float
