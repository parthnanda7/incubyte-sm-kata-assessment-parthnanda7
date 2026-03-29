from pydantic import BaseModel, ConfigDict, field_validator


class EmployeeCreate(BaseModel):
    full_name: str
    job_title: str
    country: str
    salary: float

    @field_validator("full_name", "job_title", "country", mode="before")
    @classmethod
    def strip_and_require_non_empty(cls, value: str) -> str:
        if isinstance(value, str):
            stripped = value.strip()
            if not stripped:
                raise ValueError("Field cannot be empty or whitespace only")
            return stripped
        return value

    @field_validator("salary")
    @classmethod
    def salary_must_not_be_negative(cls, value: float) -> float:
        if value < 0:
            raise ValueError("Salary must not be negative")
        return value


class EmployeeUpdate(BaseModel):
    full_name: str | None = None
    job_title: str | None = None
    country: str | None = None
    salary: float | None = None

    @field_validator("full_name", "job_title", "country", mode="before")
    @classmethod
    def strip_and_require_non_empty(cls, value: str) -> str:
        if isinstance(value, str):
            stripped = value.strip()
            if not stripped:
                raise ValueError("Field cannot be empty or whitespace only")
            return stripped
        return value

    @field_validator("salary")
    @classmethod
    def salary_must_not_be_negative(cls, value: float) -> float:
        if value is not None and value < 0:
            raise ValueError("Salary must not be negative")
        return value


class EmployeeResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    full_name: str
    job_title: str
    country: str
    salary: float
