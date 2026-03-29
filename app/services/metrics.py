from sqlalchemy.orm import Session
from sqlalchemy import func
from app.models.employee import Employee


def get_country_metrics(db: Session, country: str):
    employees = db.query(Employee).filter(func.lower(Employee.country) == country.lower()).all()
    if not employees:
        return None
    salaries = [e.salary for e in employees]
    return {
        "country": country,
        "min_salary": min(salaries),
        "max_salary": max(salaries),
        "avg_salary": sum(salaries) / len(salaries)
    }


def get_job_title_metrics(db: Session, job_title: str):
    employees = db.query(Employee).filter(func.lower(Employee.job_title) == job_title.lower()).all()
    if not employees:
        return None
    salaries = [e.salary for e in employees]
    return {
        "job_title": job_title,
        "avg_salary": sum(salaries) / len(salaries)
    }
