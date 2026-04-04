from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.dependencies import get_db
from app.core.response import success_response, APIResponse
from app.modules.salary.schema import SalaryCreate, SalaryUpdate, SalaryResponse
from app.modules.salary import service as svc

router = APIRouter(prefix="/salary", tags=["Salary"])

@router.get("/{employee_id}", response_model=APIResponse)
def get_salary_history(employee_id: int, db: Session = Depends(get_db)):
    data = svc.get_salary_history(db, employee_id)
    return success_response("Salary history fetched", [SalaryResponse.model_validate(s) for s in data])

@router.post("/", response_model=APIResponse, status_code=201)
def create_salary(data: SalaryCreate, db: Session = Depends(get_db)):
    obj = svc.add_salary(db, data)
    return success_response("Salary record created", SalaryResponse.model_validate(obj))

@router.put("/{salary_id}", response_model=APIResponse)
def update_salary(salary_id: int, data: SalaryUpdate, db: Session = Depends(get_db)):
    obj = svc.edit_salary(db, salary_id, data)
    return success_response("Salary updated", SalaryResponse.model_validate(obj))