from sqlalchemy.orm import Session
from app.modules.shifts import repository as repo
from app.modules.shifts.schema import ShiftCreate, ShiftUpdate, EmployeeShiftCreate
from app.core.exceptions import NotFoundException

def get_shifts(db: Session):
    return repo.get_all_shifts(db)

def get_shift(db: Session, shift_id: int):
    obj = repo.get_shift_by_id(db, shift_id)
    if not obj:
        raise NotFoundException(f"Shift {shift_id} not found")
    return obj

def add_shift(db: Session, data: ShiftCreate):
    return repo.create_shift(db, data)

def edit_shift(db: Session, shift_id: int, data: ShiftUpdate):
    obj = get_shift(db, shift_id)
    return repo.update_shift(db, obj, data)

def remove_shift(db: Session, shift_id: int):
    obj = get_shift(db, shift_id)
    repo.delete_shift(db, obj)

def get_employee_shifts(db: Session, employee_id: int):
    return repo.get_shifts_by_employee(db, employee_id)

def assign_employee_shift(db: Session, data: EmployeeShiftCreate):
    return repo.assign_shift(db, data)