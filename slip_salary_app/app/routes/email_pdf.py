from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import date
from app.database import SessionLocal
from app.repositories.employee_repo import get_employees_by_manager
from app.repositories.salary_repo import get_salary_for_employee_in_month
from app.utils.pdf_generator import generate_protected_pdf
from app.utils.email_sender import send_email_with_attachment
from app.utils.file_archiver import archive_file
from app.utils.auth import get_current_manager
router = APIRouter()

def get_session_local():
    yield SessionLocal()

@router.post("/sendPdfToEmployees")
def send_pdf_report(db: Session = Depends(get_session_local), manager=Depends(get_current_manager)):
    manager_id = manager.id
    employees = get_employees_by_manager(db, manager_id)
    if not employees:
        raise HTTPException(status_code=404, detail="No employees found for this manager")

    today = date.today()
    sent_pdfs = []

    for emp in employees:
        salary = get_salary_for_employee_in_month(db, emp.id, today.year, today.month)
        if not salary:
            continue

        try:
            pdf_path = generate_protected_pdf(emp, salary)

            archived_path = archive_file(pdf_path)

            send_email_with_attachment(
                to_email=emp.email,
                subject=f"[Slip App] Fluturaș salariu {today.strftime('%B %Y')}",
                body="Atașat găsești fluturașul salarial parola este CNP-ul tău.",
                attachment_path=archived_path
            )

            sent_pdfs.append({
                "email": emp.email,
                "archived_path": archived_path
            })

        except Exception as e:
            print(f"Eroare la {emp.email}: {e}")
            continue

    if not sent_pdfs:
        raise HTTPException(status_code=500, detail="Niciun PDF nu a fost trimis.")

    return {
        "message": f"PDF-uri trimise și arhivate către {len(sent_pdfs)} angajați.",
        "details": sent_pdfs
    }

