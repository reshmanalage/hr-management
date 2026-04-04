from sqlalchemy.orm import Session
from typing import Optional
from app.modules.compliance.model import EmployeeCompliance
from app.modules.compliance.schema import ComplianceCreate, ComplianceUpdate

def get_by_employee_id(db: Session, employee_id: int) -> Optional[EmployeeCompliance]:
    return db.query(EmployeeCompliance).filter(
        EmployeeCompliance.employee_id == employee_id
    ).first()

def create_compliance(db: Session, data: ComplianceCreate) -> EmployeeCompliance:
    obj = EmployeeCompliance(**data.model_dump())
    db.add(obj); db.commit(); db.refresh(obj)
    return obj

def update_compliance(db: Session, obj: EmployeeCompliance, data: ComplianceUpdate) -> EmployeeCompliance:
    for k, v in data.model_dump(exclude_unset=True).items():
        setattr(obj, k, v)
    db.commit(); db.refresh(obj)
    return obj