from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import date
from app.database import SessionLocal
from app.repositories.employee_repo import get_employees_by_manager
from app.repositories.salary_repo import get_salary_for_employee_in_month
from app.utils.csv_generator import generate_employee_summary_csv
from app.utils.auth import get_current_manager

router = APIRouter()

def get_session_local():
    yield SessionLocal()

@router.post("/createAggregatedEmployeeData")
def create_csv_summary(db: Session = Depends(get_session_local), manager=Depends(get_current_manager)):
    manager_id = manager.id
    employees = get_employees_by_manager(db, manager_id)
    if not employees:
        raise HTTPException(status_code=404, detail="Niciun angajat gasit")

    today = date.today()
    data = []

    for emp in employees:
        salary = get_salary_for_employee_in_month(db, emp.id, today.year, today.month)
        if not salary:
            continue
        data.append({
            "Employee name": f"{emp.first_name} {emp.last_name}",
            "Salary": salary.amount,
            "Working days": salary.working_days,
            "Vacation days": salary.vacation_days,
            "Bonus": salary.bonus
        })

    if not data:
        raise HTTPException(status_code=404, detail="Nu s-a gasit niciun salar pentru angajati")

    file_path = generate_employee_summary_csv(emp.manager.email, data)
    return {"message": "CSV file generated", "file_path": file_path}
