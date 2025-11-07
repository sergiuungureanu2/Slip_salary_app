from sqlalchemy.orm import Session
from app.models.employee import Employee

def get_employees_by_manager(db: Session, manager_id: int):
    return db.query(Employee).filter(Employee.manager_id == manager_id).all()
