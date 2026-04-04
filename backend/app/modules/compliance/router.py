from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.dependencies import get_db
from app.core.response import success_response, APIResponse
from app.modules.compliance.schema import ComplianceCreate, ComplianceUpdate, ComplianceResponse
from app.modules.compliance import service as svc

router = APIRouter(prefix="/compliance", tags=["Compliance"])

@router.get("/{employee_id}", response_model=APIResponse)
def get_compliance(employee_id: int, db: Session = Depends(get_db)):
    data = svc.get_compliance(db, employee_id)
    return success_response("Compliance fetched", ComplianceResponse.model_validate(data))

@router.post("/", response_model=APIResponse, status_code=201)
def create_compliance(data: ComplianceCreate, db: Session = Depends(get_db)):
    obj = svc.add_compliance(db, data)
    return success_response("Compliance created", ComplianceResponse.model_validate(obj))

@router.put("/{employee_id}", response_model=APIResponse)
def update_compliance(employee_id: int, data: ComplianceUpdate, db: Session = Depends(get_db)):
    obj = svc.edit_compliance(db, employee_id, data)
    return success_response("Compliance updated", ComplianceResponse.model_validate(obj))