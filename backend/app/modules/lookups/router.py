from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.dependencies import get_db
from app.core.response import success_response, APIResponse
from app.modules.lookups import service as svc
from app.modules.lookups.schema import (
    DepartmentCreate, DepartmentUpdate, DepartmentResponse,
    DesignationCreate, DesignationUpdate, DesignationResponse,
    LocationCreate, LocationUpdate, LocationResponse,
    LevelCreate, LevelUpdate, LevelResponse,
)

router = APIRouter(prefix="/lookups", tags=["Lookups"])

# ── Departments ────────────────────────────────────
@router.get("/departments", response_model=APIResponse)
def list_departments(db: Session = Depends(get_db)):
    data = svc.get_departments(db)
    return success_response("Departments fetched", [DepartmentResponse.model_validate(d) for d in data])

@router.get("/departments/{id}", response_model=APIResponse)
def get_department(id: int, db: Session = Depends(get_db)):
    return success_response("OK", DepartmentResponse.model_validate(svc.get_department(db, id)))

@router.post("/departments", response_model=APIResponse, status_code=201)
def create_department(data: DepartmentCreate, db: Session = Depends(get_db)):
    return success_response("Department created", DepartmentResponse.model_validate(svc.add_department(db, data)))

@router.put("/departments/{id}", response_model=APIResponse)
def update_department(id: int, data: DepartmentUpdate, db: Session = Depends(get_db)):
    return success_response("Department updated", DepartmentResponse.model_validate(svc.edit_department(db, id, data)))

@router.delete("/departments/{id}", response_model=APIResponse)
def delete_department(id: int, db: Session = Depends(get_db)):
    svc.remove_department(db, id)
    return success_response("Department deleted")

# ── Designations ───────────────────────────────────
@router.get("/designations", response_model=APIResponse)
def list_designations(db: Session = Depends(get_db)):
    data = svc.get_designations(db)
    return success_response("Designations fetched", [DesignationResponse.model_validate(d) for d in data])

@router.get("/designations/{id}", response_model=APIResponse)
def get_designation(id: int, db: Session = Depends(get_db)):
    return success_response("OK", DesignationResponse.model_validate(svc.get_designation(db, id)))

@router.post("/designations", response_model=APIResponse, status_code=201)
def create_designation(data: DesignationCreate, db: Session = Depends(get_db)):
    return success_response("Designation created", DesignationResponse.model_validate(svc.add_designation(db, data)))

@router.put("/designations/{id}", response_model=APIResponse)
def update_designation(id: int, data: DesignationUpdate, db: Session = Depends(get_db)):
    return success_response("Designation updated", DesignationResponse.model_validate(svc.edit_designation(db, id, data)))

@router.delete("/designations/{id}", response_model=APIResponse)
def delete_designation(id: int, db: Session = Depends(get_db)):
    svc.remove_designation(db, id)
    return success_response("Designation deleted")

# ── Locations ──────────────────────────────────────
@router.get("/locations", response_model=APIResponse)
def list_locations(db: Session = Depends(get_db)):
    data = svc.get_locations(db)
    return success_response("Locations fetched", [LocationResponse.model_validate(d) for d in data])

@router.get("/locations/{id}", response_model=APIResponse)
def get_location(id: int, db: Session = Depends(get_db)):
    return success_response("OK", LocationResponse.model_validate(svc.get_location(db, id)))

@router.post("/locations", response_model=APIResponse, status_code=201)
def create_location(data: LocationCreate, db: Session = Depends(get_db)):
    return success_response("Location created", LocationResponse.model_validate(svc.add_location(db, data)))

@router.put("/locations/{id}", response_model=APIResponse)
def update_location(id: int, data: LocationUpdate, db: Session = Depends(get_db)):
    return success_response("Location updated", LocationResponse.model_validate(svc.edit_location(db, id, data)))

@router.delete("/locations/{id}", response_model=APIResponse)
def delete_location(id: int, db: Session = Depends(get_db)):
    svc.remove_location(db, id)
    return success_response("Location deleted")

# ── Levels ─────────────────────────────────────────
@router.get("/levels", response_model=APIResponse)
def list_levels(db: Session = Depends(get_db)):
    data = svc.get_levels(db)
    return success_response("Levels fetched", [LevelResponse.model_validate(d) for d in data])

@router.get("/levels/{id}", response_model=APIResponse)
def get_level(id: int, db: Session = Depends(get_db)):
    return success_response("OK", LevelResponse.model_validate(svc.get_level(db, id)))

@router.post("/levels", response_model=APIResponse, status_code=201)
def create_level(data: LevelCreate, db: Session = Depends(get_db)):
    return success_response("Level created", LevelResponse.model_validate(svc.add_level(db, data)))

@router.put("/levels/{id}", response_model=APIResponse)
def update_level(id: int, data: LevelUpdate, db: Session = Depends(get_db)):
    return success_response("Level updated", LevelResponse.model_validate(svc.edit_level(db, id, data)))

@router.delete("/levels/{id}", response_model=APIResponse)
def delete_level(id: int, db: Session = Depends(get_db)):
    svc.remove_level(db, id)
    return success_response("Level deleted")