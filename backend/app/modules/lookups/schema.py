from pydantic import BaseModel
from typing import Optional
from datetime import datetime

# ── Department ─────────────────────────────────────
class DepartmentCreate(BaseModel):
    department_name: str
    department_code: str

class DepartmentUpdate(BaseModel):
    department_name: Optional[str] = None
    department_code: Optional[str] = None

class DepartmentResponse(BaseModel):
    department_id:   int
    department_name: str
    department_code: str
    created_at:      Optional[datetime]
    model_config = {"from_attributes": True}

# ── Designation ────────────────────────────────────
class DesignationCreate(BaseModel):
    designation_name: str
    designation_code: str

class DesignationUpdate(BaseModel):
    designation_name: Optional[str] = None
    designation_code: Optional[str] = None

class DesignationResponse(BaseModel):
    designation_id:   int
    designation_name: str
    designation_code: str
    created_at:       Optional[datetime]
    model_config = {"from_attributes": True}

# ── Location ───────────────────────────────────────
class LocationCreate(BaseModel):
    location_name: str
    city:          Optional[str] = None
    state:         Optional[str] = None

class LocationUpdate(BaseModel):
    location_name: Optional[str] = None
    city:          Optional[str] = None
    state:         Optional[str] = None

class LocationResponse(BaseModel):
    location_id:   int
    location_name: str
    city:          Optional[str]
    state:         Optional[str]
    created_at:    Optional[datetime]
    model_config = {"from_attributes": True}

# ── Level ──────────────────────────────────────────
class LevelCreate(BaseModel):
    level_name: str
    level_code: str

class LevelUpdate(BaseModel):
    level_name: Optional[str] = None
    level_code: Optional[str] = None

class LevelResponse(BaseModel):
    level_id:   int
    level_name: str
    level_code: str
    created_at: Optional[datetime]
    model_config = {"from_attributes": True}