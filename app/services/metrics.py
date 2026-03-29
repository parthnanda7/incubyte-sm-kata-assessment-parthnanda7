from sqlalchemy.orm import Session
from sqlalchemy import func
from app.models.employee import Employee


def get_country_metrics(db: Session, country: str):
    """Return min, max, avg salary for a country using SQL aggregation."""
    result = db.query(
        func.min(Employee.salary),
        func.max(Employee.salary),
        func.avg(Employee.salary)
    ).filter(func.lower(Employee.country) == country.lower()).one()
    if result[0] is None:
        return None
    return {
        "country": country,
        "min_salary": result[0],
        "max_salary": result[1],
        "avg_salary": result[2]
    }


def get_job_title_metrics(db: Session, job_title: str):
    """Return avg salary for a job title using SQL aggregation."""
    result = db.query(
        func.avg(Employee.salary)
    ).filter(func.lower(Employee.job_title) == job_title.lower()).one()
    if result[0] is None:
        return None
    return {
        "job_title": job_title,
        "avg_salary": result[0]
    }
