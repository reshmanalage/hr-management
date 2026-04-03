from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from typing import List
from app.dependencies import get_db
from app.modules.employees.schema import EmployeeCreate, EmployeeUpdate, EmployeeResponse
from app.modules.employees.service import (
    fetch_all_employees, fetch_employee,
    enroll_employee, modify_employee, remove_employee
)
from app.core.response import success_response, APIResponse

router = APIRouter(prefix="/employees", tags=["Employees"])

@router.get("/", response_model=APIResponse)
def list_employees(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, le=500),
    db: Session = Depends(get_db)
):
    employees = fetch_all_employees(db, skip, limit)
    return success_response("Employees fetched successfully", employees)

@router.get("/{employee_id}", response_model=APIResponse)
def get_employee(employee_id: int, db: Session = Depends(get_db)):
    employee = fetch_employee(db, employee_id)
    return success_response("Employee fetched successfully", EmployeeResponse.model_validate(employee))

@router.post("/", response_model=APIResponse, status_code=201)
def create_employee(data: EmployeeCreate, db: Session = Depends(get_db)):
    employee = enroll_employee(db, data)
    return success_response("Employee enrolled successfully", EmployeeResponse.model_validate(employee))

@router.put("/{employee_id}", response_model=APIResponse)
def update_employee(employee_id: int, data: EmployeeUpdate, db: Session = Depends(get_db)):
    employee = modify_employee(db, employee_id, data)
    return success_response("Employee updated successfully", EmployeeResponse.model_validate(employee))

@router.delete("/{employee_id}", response_model=APIResponse)
def delete_employee(employee_id: int, db: Session = Depends(get_db)):
    result = remove_employee(db, employee_id)
    return success_response(result["message"])