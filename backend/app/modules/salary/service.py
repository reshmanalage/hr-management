from sqlalchemy.orm import Session
from app.modules.salary import repository as repo
from app.modules.salary.schema import SalaryCreate, SalaryUpdate
from app.core.exceptions import NotFoundException

def get_salary_history(db: Session, employee_id: int):
    return repo.get_salary_by_employee(db, employee_id)

def get_salary(db: Session, salary_id: int):
    obj = repo.get_salary_by_id(db, salary_id)
    if not obj:
        raise NotFoundException(f"Salary record {salary_id} not found")
    return obj

def add_salary(db: Session, data: SalaryCreate):
    return repo.create_salary(db, data)

def edit_salary(db: Session, salary_id: int, data: SalaryUpdate):
    obj = get_salary(db, salary_id)
    return repo.update_salary(db, obj, data)