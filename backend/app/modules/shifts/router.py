from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.dependencies import get_db
from app.core.response import success_response, APIResponse
from app.modules.shifts.schema import (
    ShiftCreate, ShiftUpdate, ShiftResponse,
    EmployeeShiftCreate, EmployeeShiftResponse
)
from app.modules.shifts import service as svc

router = APIRouter(prefix="/shifts", tags=["Shifts"])

@router.get("/", response_model=APIResponse)
def list_shifts(db: Session = Depends(get_db)):
    data = svc.get_shifts(db)
    return success_response("Shifts fetched", [ShiftResponse.model_validate(s) for s in data])

@router.get("/{shift_id}", response_model=APIResponse)
def get_shift(shift_id: int, db: Session = Depends(get_db)):
    return success_response("OK", ShiftResponse.model_validate(svc.get_shift(db, shift_id)))

@router.post("/", response_model=APIResponse, status_code=201)
def create_shift(data: ShiftCreate, db: Session = Depends(get_db)):
    return success_response("Shift created", ShiftResponse.model_validate(svc.add_shift(db, data)))

@router.put("/{shift_id}", response_model=APIResponse)
def update_shift(shift_id: int, data: ShiftUpdate, db: Session = Depends(get_db)):
    return success_response("Shift updated", ShiftResponse.model_validate(svc.edit_shift(db, shift_id, data)))

@router.delete("/{shift_id}", response_model=APIResponse)
def delete_shift(shift_id: int, db: Session = Depends(get_db)):
    svc.remove_shift(db, shift_id)
    return success_response("Shift deleted")

@router.get("/employee/{employee_id}", response_model=APIResponse)
def get_employee_shifts(employee_id: int, db: Session = Depends(get_db)):
    data = svc.get_employee_shifts(db, employee_id)
    return success_response("Employee shifts fetched", [EmployeeShiftResponse.model_validate(s) for s in data])

@router.post("/assign", response_model=APIResponse, status_code=201)
def assign_shift(data: EmployeeShiftCreate, db: Session = Depends(get_db)):
    obj = svc.assign_employee_shift(db, data)
    return success_response("Shift assigned", EmployeeShiftResponse.model_validate(obj))