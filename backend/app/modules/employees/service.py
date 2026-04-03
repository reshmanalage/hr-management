from sqlalchemy.orm import Session
from app.modules.employees.repository import (
    get_all_employees, get_employee_by_id, get_employee_by_code,
    get_employee_by_aadhar, create_employee, update_employee, delete_employee
)
from app.modules.employees.schema import EmployeeCreate, EmployeeUpdate
from app.core.exceptions import NotFoundException, AlreadyExistsException

def fetch_all_employees(db: Session, skip: int = 0, limit: int = 100):
    return get_all_employees(db, skip, limit)

def fetch_employee(db: Session, employee_id: int):
    employee = get_employee_by_id(db, employee_id)
    if not employee:
        raise NotFoundException(f"Employee with ID {employee_id} not found")
    return employee

def enroll_employee(db: Session, data: EmployeeCreate):
    if get_employee_by_code(db, data.employee_code):
        raise AlreadyExistsException(f"Employee code '{data.employee_code}' already exists")
    if data.aadhar_number and get_employee_by_aadhar(db, data.aadhar_number):
        raise AlreadyExistsException(f"Aadhar number already registered")
    return create_employee(db, data)

def modify_employee(db: Session, employee_id: int, data: EmployeeUpdate):
    employee = fetch_employee(db, employee_id)
    return update_employee(db, employee, data)

def remove_employee(db: Session, employee_id: int):
    employee = fetch_employee(db, employee_id)
    delete_employee(db, employee)
    return {"message": f"Employee {employee_id} deleted successfully"}