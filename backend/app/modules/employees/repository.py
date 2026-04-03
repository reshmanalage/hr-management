from sqlalchemy.orm import Session
from typing import Optional
from app.modules.employees.model import Employee
from app.modules.employees.schema import EmployeeCreate, EmployeeUpdate

def get_all_employees(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Employee).offset(skip).limit(limit).all()

def get_employee_by_id(db: Session, employee_id: int) -> Optional[Employee]:
    return db.query(Employee).filter(Employee.employee_id == employee_id).first()

def get_employee_by_code(db: Session, employee_code: str) -> Optional[Employee]:
    return db.query(Employee).filter(Employee.employee_code == employee_code).first()

def get_employee_by_aadhar(db: Session, aadhar_number: str) -> Optional[Employee]:
    return db.query(Employee).filter(Employee.aadhar_number == aadhar_number).first()

def create_employee(db: Session, data: EmployeeCreate) -> Employee:
    employee = Employee(**data.model_dump())
    db.add(employee)
    db.commit()
    db.refresh(employee)
    return employee

def update_employee(db: Session, employee: Employee, data: EmployeeUpdate) -> Employee:
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(employee, field, value)
    db.commit()
    db.refresh(employee)
    return employee

def delete_employee(db: Session, employee: Employee) -> None:
    db.delete(employee)
    db.commit()