from sqlalchemy.orm import Session
from typing import Optional, List
from app.modules.shifts.model import Shift, EmployeeShift
from app.modules.shifts.schema import ShiftCreate, ShiftUpdate, EmployeeShiftCreate

def get_all_shifts(db: Session) -> List[Shift]:
    return db.query(Shift).all()

def get_shift_by_id(db: Session, shift_id: int) -> Optional[Shift]:
    return db.query(Shift).filter(Shift.shift_id == shift_id).first()

def create_shift(db: Session, data: ShiftCreate) -> Shift:
    obj = Shift(**data.model_dump())
    db.add(obj); db.commit(); db.refresh(obj)
    return obj

def update_shift(db: Session, obj: Shift, data: ShiftUpdate) -> Shift:
    for k, v in data.model_dump(exclude_unset=True).items():
        setattr(obj, k, v)
    db.commit(); db.refresh(obj)
    return obj

def delete_shift(db: Session, obj: Shift):
    db.delete(obj); db.commit()

def get_shifts_by_employee(db: Session, employee_id: int) -> List[EmployeeShift]:
    return db.query(EmployeeShift).filter(
        EmployeeShift.employee_id == employee_id
    ).all()

def assign_shift(db: Session, data: EmployeeShiftCreate) -> EmployeeShift:
    obj = EmployeeShift(**data.model_dump())
    db.add(obj); db.commit(); db.refresh(obj)
    return obj