from sqlalchemy.orm import Session
from typing import Optional, List
from app.modules.salary.model import EmployeeSalary
from app.modules.salary.schema import SalaryCreate, SalaryUpdate

def get_salary_by_employee(db: Session, employee_id: int) -> List[EmployeeSalary]:
    return db.query(EmployeeSalary).filter(
        EmployeeSalary.employee_id == employee_id
    ).order_by(EmployeeSalary.effective_from.desc()).all()

def get_salary_by_id(db: Session, salary_id: int) -> Optional[EmployeeSalary]:
    return db.query(EmployeeSalary).filter(
        EmployeeSalary.salary_id == salary_id
    ).first()

def create_salary(db: Session, data: SalaryCreate) -> EmployeeSalary:
    obj = EmployeeSalary(**data.model_dump())
    db.add(obj); db.commit(); db.refresh(obj)
    return obj

def update_salary(db: Session, obj: EmployeeSalary, data: SalaryUpdate) -> EmployeeSalary:
    for k, v in data.model_dump(exclude_unset=True).items():
        setattr(obj, k, v)
    db.commit(); db.refresh(obj)
    return obj