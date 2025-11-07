from sqlalchemy.orm import Session
from datetime import date
from calendar import monthrange
from app.database import SessionLocal, engine
from app.models.manager import Manager
from app.models.employee import Employee
from app.models.salary import Salary
from app.utils.auth import hash_password 

db: Session = SessionLocal()

db.query(Salary).delete()
db.query(Employee).delete()
db.query(Manager).delete()
db.commit()


manager1 = Manager(
    first_name="Ion",
    last_name="Popescu",
    email="email@example.com",
    password=hash_password("1234"),  
)
manager2 = Manager(
    first_name="Ion",
    last_name="Popescu",
    email="email@example.com",
    password=hash_password("1234"),
)
db.add_all([manager1, manager2])
db.commit()
db.refresh(manager1)
db.refresh(manager2)


employees = [
    Employee(first_name="Petrut", last_name="Olaru", cnp="1980101012345", email="email@example.com", manager_id=manager1.id),
    Employee(first_name="Maria", last_name="Olaru", cnp="1980202023456", email="email@example.com", manager_id=manager1.id),
    Employee(first_name="Elena", last_name="Dumitru", cnp="2980303034567", email="email@example.com", manager_id=manager2.id),
    Employee(first_name="Vlad", last_name="Cristea", cnp="1980404045678", email="email@example.com", manager_id=manager2.id),
    Employee(first_name="Camelia", last_name="Voicu", cnp="2980505056789", email="email@example.com", manager_id=manager2.id),
    Employee(first_name="George", last_name="Matei", cnp="1980606067890", email="email@example.com", manager_id=manager2.id),
]

db.add_all(employees)
db.commit()


today = date.today()
num_days = monthrange(today.year, today.month)[1]
working_days = 21 

for emp in employees:
    salary = Salary(
        employee_id=emp.id,
        date=date(today.year, today.month, 1),
        amount=5000.0,
        bonus=500.0 if emp.first_name in ["Ana", "Vlad"] else 0.0,
        vacation_days=2 if emp.first_name in ["Ion", "Camelia"] else 0,
        working_days=working_days
    )
    db.add(salary)

db.commit()
db.close()

print("✅ Seed complet: 2 manageri, 6 angajați, salarii create.")
