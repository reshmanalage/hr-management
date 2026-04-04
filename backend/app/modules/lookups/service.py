from sqlalchemy.orm import Session
from app.modules.lookups import repository as repo
from app.modules.lookups.schema import (
    DepartmentCreate, DepartmentUpdate,
    DesignationCreate, DesignationUpdate,
    LocationCreate, LocationUpdate,
    LevelCreate, LevelUpdate,
)
from app.core.exceptions import NotFoundException, AlreadyExistsException

# ── Department ─────────────────────────────────────
def get_departments(db: Session):
    return repo.get_all_departments(db)

def get_department(db: Session, id: int):
    obj = repo.get_department_by_id(db, id)
    if not obj: raise NotFoundException("Department not found")
    return obj

def add_department(db: Session, data: DepartmentCreate):
    if repo.get_department_by_code(db, data.department_code):
        raise AlreadyExistsException(f"Department code '{data.department_code}' already exists")
    return repo.create_department(db, data.department_name, data.department_code)

def edit_department(db: Session, id: int, data: DepartmentUpdate):
    obj = get_department(db, id)
    return repo.update_department(db, obj, data.model_dump(exclude_unset=True))

def remove_department(db: Session, id: int):
    obj = get_department(db, id)
    repo.delete_department(db, obj)

# ── Designation ────────────────────────────────────
def get_designations(db: Session):
    return repo.get_all_designations(db)

def get_designation(db: Session, id: int):
    obj = repo.get_designation_by_id(db, id)
    if not obj: raise NotFoundException("Designation not found")
    return obj

def add_designation(db: Session, data: DesignationCreate):
    if repo.get_designation_by_code(db, data.designation_code):
        raise AlreadyExistsException(f"Designation code '{data.designation_code}' already exists")
    return repo.create_designation(db, data.designation_name, data.designation_code)

def edit_designation(db: Session, id: int, data: DesignationUpdate):
    obj = get_designation(db, id)
    return repo.update_designation(db, obj, data.model_dump(exclude_unset=True))

def remove_designation(db: Session, id: int):
    obj = get_designation(db, id)
    repo.delete_designation(db, obj)

# ── Location ───────────────────────────────────────
def get_locations(db: Session):
    return repo.get_all_locations(db)

def get_location(db: Session, id: int):
    obj = repo.get_location_by_id(db, id)
    if not obj: raise NotFoundException("Location not found")
    return obj

def add_location(db: Session, data: LocationCreate):
    return repo.create_location(db, data.location_name, data.city, data.state)

def edit_location(db: Session, id: int, data: LocationUpdate):
    obj = get_location(db, id)
    return repo.update_location(db, obj, data.model_dump(exclude_unset=True))

def remove_location(db: Session, id: int):
    obj = get_location(db, id)
    repo.delete_location(db, obj)

# ── Level ──────────────────────────────────────────
def get_levels(db: Session):
    return repo.get_all_levels(db)

def get_level(db: Session, id: int):
    obj = repo.get_level_by_id(db, id)
    if not obj: raise NotFoundException("Level not found")
    return obj

def add_level(db: Session, data: LevelCreate):
    if repo.get_level_by_code(db, data.level_code):
        raise AlreadyExistsException(f"Level code '{data.level_code}' already exists")
    return repo.create_level(db, data.level_name, data.level_code)

def edit_level(db: Session, id: int, data: LevelUpdate):
    obj = get_level(db, id)
    return repo.update_level(db, obj, data.model_dump(exclude_unset=True))

def remove_level(db: Session, id: int):
    obj = get_level(db, id)
    repo.delete_level(db, obj)