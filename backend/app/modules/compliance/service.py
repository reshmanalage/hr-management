from sqlalchemy.orm import Session
from app.modules.compliance import repository as repo
from app.modules.compliance.schema import ComplianceCreate, ComplianceUpdate
from app.core.exceptions import NotFoundException, AlreadyExistsException

def get_compliance(db: Session, employee_id: int):
    obj = repo.get_by_employee_id(db, employee_id)
    if not obj:
        raise NotFoundException(f"Compliance record not found for employee {employee_id}")
    return obj

def add_compliance(db: Session, data: ComplianceCreate):
    if repo.get_by_employee_id(db, data.employee_id):
        raise AlreadyExistsException("Compliance record already exists for this employee")
    return repo.create_compliance(db, data)

def edit_compliance(db: Session, employee_id: int, data: ComplianceUpdate):
    obj = get_compliance(db, employee_id)
    return repo.update_compliance(db, obj, data)