from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import date
from app.database import SessionLocal
from app.repositories.employee_repo import get_employees_by_manager
from app.repositories.salary_repo import get_salary_for_employee_in_month
from app.utils.pdf_generator import generate_protected_pdf
from app.utils.file_archiver import archive_file
from app.utils.auth import get_current_manager
router = APIRouter()

def get_session_local():
    yield SessionLocal()

@router.post("/createPdfForEmployees")
def create_pdf_reports(db: Session = Depends(get_session_local), manager=Depends(get_current_manager)):
    manager_id = manager.id
    employees = get_employees_by_manager(db, manager_id)

    if not employees:
        raise HTTPException(status_code=404, detail="Niciun angajat gasit")

    today = date.today()
    generated_paths = []

    for emp in employees:
        salary = get_salary_for_employee_in_month(db, emp.id, today.year, today.month)
        if not salary:
            continue

        pdf_path = generate_protected_pdf(emp, salary)
        archived_path = archive_file(pdf_path)
        generated_paths.append(archived_path)

    if not generated_paths:
        raise HTTPException(status_code=404, detail="Nu s-a gasit niciun salar pentru aceasta luna")

    return {
        "message": f"PDF-uri generate și arhivate pentru {len(generated_paths)} angajați.",
        "files": generated_paths
    }
