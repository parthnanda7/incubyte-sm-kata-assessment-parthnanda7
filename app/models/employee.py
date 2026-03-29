from uuid import uuid4

from sqlalchemy import Column, Float, String, Index

from app.database import Base


class Employee(Base):
    __tablename__ = "employees"
    __table_args__ = (
        Index("ix_employee_country", "country"),
        Index("ix_employee_job_title", "job_title"),
        Index("ix_employee_salary", "salary"),
    )

    id = Column(String, primary_key=True, default=lambda: str(uuid4()))
    full_name = Column(String, nullable=False)
    job_title = Column(String, nullable=False)
    country = Column(String, nullable=False)
    salary = Column(Float, nullable=False)
