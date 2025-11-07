from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base

class Employee(Base):
    __tablename__ = "employees"

    id = Column(Integer, primary_key=True, index=True)
    first_name = Column(String, nullable=False)
    last_name = Column(String, nullable=False)
    cnp = Column(String, unique=True, nullable=False)
    email = Column(String, unique=True, nullable=False)
    manager_id = Column(Integer, ForeignKey("managers.id"))

    manager = relationship("Manager", backref="employees")
