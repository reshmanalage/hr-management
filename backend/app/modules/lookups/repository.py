from sqlalchemy.orm import Session
from typing import Optional
from app.modules.lookups.model import Department, Designation, Location, Level

# ── Department ─────────────────────────────────────
def get_all_departments(db: Session):
    return db.query(Department).all()

def get_department_by_id(db: Session, id: int) -> Optional[Department]:
    return db.query(Department).filter(Department.department_id == id).first()

def get_department_by_code(db: Session, code: str) -> Optional[Department]:
    return db.query(Department).filter(Department.department_code == code).first()

def create_department(db: Session, name: str, code: str) -> Department:
    obj = Department(department_name=name, department_code=code)
    db.add(obj); db.commit(); db.refresh(obj)
    return obj

def update_department(db: Session, obj: Department, data: dict) -> Department:
    for k, v in data.items(): setattr(obj, k, v)
    db.commit(); db.refresh(obj)
    return obj

def delete_department(db: Session, obj: Department):
    db.delete(obj); db.commit()

# ── Designation ────────────────────────────────────
def get_all_designations(db: Session):
    return db.query(Designation).all()

def get_designation_by_id(db: Session, id: int) -> Optional[Designation]:
    return db.query(Designation).filter(Designation.designation_id == id).first()

def get_designation_by_code(db: Session, code: str) -> Optional[Designation]:
    return db.query(Designation).filter(Designation.designation_code == code).first()

def create_designation(db: Session, name: str, code: str) -> Designation:
    obj = Designation(designation_name=name, designation_code=code)
    db.add(obj); db.commit(); db.refresh(obj)
    return obj

def update_designation(db: Session, obj: Designation, data: dict) -> Designation:
    for k, v in data.items(): setattr(obj, k, v)
    db.commit(); db.refresh(obj)
    return obj

def delete_designation(db: Session, obj: Designation):
    db.delete(obj); db.commit()

# ── Location ───────────────────────────────────────
def get_all_locations(db: Session):
    return db.query(Location).all()

def get_location_by_id(db: Session, id: int) -> Optional[Location]:
    return db.query(Location).filter(Location.location_id == id).first()

def create_location(db: Session, name: str, city: str, state: str) -> Location:
    obj = Location(location_name=name, city=city, state=state)
    db.add(obj); db.commit(); db.refresh(obj)
    return obj

def update_location(db: Session, obj: Location, data: dict) -> Location:
    for k, v in data.items(): setattr(obj, k, v)
    db.commit(); db.refresh(obj)
    return obj

def delete_location(db: Session, obj: Location):
    db.delete(obj); db.commit()

# ── Level ──────────────────────────────────────────
def get_all_levels(db: Session):
    return db.query(Level).all()

def get_level_by_id(db: Session, id: int) -> Optional[Level]:
    return db.query(Level).filter(Level.level_id == id).first()

def get_level_by_code(db: Session, code: str) -> Optional[Level]:
    return db.query(Level).filter(Level.level_code == code).first()

def create_level(db: Session, name: str, code: str) -> Level:
    obj = Level(level_name=name, level_code=code)
    db.add(obj); db.commit(); db.refresh(obj)
    return obj

def update_level(db: Session, obj: Level, data: dict) -> Level:
    for k, v in data.items(): setattr(obj, k, v)
    db.commit(); db.refresh(obj)
    return obj

def delete_level(db: Session, obj: Level):
    db.delete(obj); db.commit()