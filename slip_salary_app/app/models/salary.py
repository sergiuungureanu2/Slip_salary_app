from sqlalchemy import Column, Integer, Float, Date, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base

class Salary(Base):
    __tablename__ = "salaries"

    id = Column(Integer, primary_key=True, index=True)
    employee_id = Column(Integer, ForeignKey("employees.id"))
    date = Column(Date, nullable=False)
    amount = Column(Float, nullable=False)
    bonus = Column(Float, default=0.0)
    vacation_days = Column(Integer, default=0)
    working_days = Column(Integer, nullable=False)

    employee = relationship("Employee", backref="salaries")
