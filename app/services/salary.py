from app.models.employee import Employee

TDS_RATES = {
    "india": 0.10,
    "united states": 0.12,
}


def calculate_salary(employee: Employee) -> dict:
    gross = employee.salary
    tds_rate = TDS_RATES.get(employee.country.lower(), 0.0)
    tds = round(gross * tds_rate, 2)
    net_salary = round(gross - tds, 2)

    return {
        "employee_id": employee.id,
        "gross_salary": gross,
        "tds": tds,
        "net_salary": net_salary,
    }
