from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import date
from app.database import SessionLocal
from app.repositories.employee_repo import get_employees_by_manager
from app.repositories.salary_repo import get_salary_for_employee_in_month
from app.utils.csv_generator import generate_employee_summary_csv
from app.utils.email_sender import send_email_with_attachment
from app.utils.file_archiver import archive_file
from app.utils.auth import get_current_manager
router = APIRouter()


def get_session_local():
    yield SessionLocal()

@router.post("/sendAggregatedEmployeeData")
def send_csv_report(db: Session = Depends(get_session_local), manager=Depends(get_current_manager)):
    manager_id = manager.id
    employees = get_employees_by_manager(db, manager_id)
    if not employees:
        raise HTTPException(status_code=404, detail="No employees found for this manager")

    today = date.today()
    data = []
    manager_email = None

    for emp in employees:
        salary = get_salary_for_employee_in_month(db, emp.id, today.year, today.month)
        if not salary:
            continue
        if not manager_email and emp.manager:
            manager_email = emp.manager.email
        data.append({
            "Employee name": f"{emp.first_name} {emp.last_name}",
            "Salary": salary.amount,
            "Working days": salary.working_days,
            "Vacation days": salary.vacation_days,
            "Bonus": salary.bonus
        })

    if not data:
        raise HTTPException(status_code=404, detail="Nu s-a gasit niciun salar pentru aceasta luna")

    if not manager_email:
        manager_email = f"manager_{manager_id}@unknown.com"

    file_path = generate_employee_summary_csv(manager_email, data)

    try:
        send_email_with_attachment(
            to_email=manager_email,
            subject=f"[Slip App] Raport salarii {today.strftime('%B %Y')}",
            body="Bună! Găsești atașat fișierul CSV cu rezumatul salariilor angajaților tăi.",
            attachment_path=file_path
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Eroare la trimiterea emailului: {str(e)}")

    try:
        archived_path = archive_file(file_path)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Eroare la arhivare: {str(e)}")

    return {
        "message": f"pdf trimis și arhivat cu succes către {manager_email}",
        "archived_path": archived_path
    }
