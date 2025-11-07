from sqlalchemy.orm import Session
from app.models.salary import Salary
from datetime import date

def get_salary_for_employee_in_month(db: Session, employee_id: int, year: int, month: int):
    return db.query(Salary).filter(
        Salary.employee_id == employee_id,
        Salary.date == date(year, month, 1)
    ).first()
