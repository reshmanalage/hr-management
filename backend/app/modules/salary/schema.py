from pydantic import BaseModel
from typing import Optional
from datetime import date, datetime
from app.core.enums import PaymentMethodEnum

class SalaryCreate(BaseModel):
    employee_id:    int
    monthly_ctc:    float
    basic_salary:   Optional[float]            = None
    hra:            Optional[float]            = None
    allowances:     Optional[float]            = None
    gross_salary:   Optional[float]            = None
    tds_amount:     float                      = 0.0
    net_salary:     Optional[float]            = None
    pt_amount:      float                      = 0.0
    ot_rate:        float                      = 0.0
    payment_method: PaymentMethodEnum          = PaymentMethodEnum.bank_transfer
    effective_from: date
    effective_to:   Optional[date]             = None

class SalaryUpdate(BaseModel):
    monthly_ctc:    Optional[float]            = None
    basic_salary:   Optional[float]            = None
    hra:            Optional[float]            = None
    allowances:     Optional[float]            = None
    gross_salary:   Optional[float]            = None
    tds_amount:     Optional[float]            = None
    net_salary:     Optional[float]            = None
    pt_amount:      Optional[float]            = None
    ot_rate:        Optional[float]            = None
    payment_method: Optional[PaymentMethodEnum] = None
    effective_from: Optional[date]             = None
    effective_to:   Optional[date]             = None

class SalaryResponse(BaseModel):
    salary_id:      int
    employee_id:    int
    monthly_ctc:    float
    basic_salary:   Optional[float]
    hra:            Optional[float]
    allowances:     Optional[float]
    gross_salary:   Optional[float]
    tds_amount:     Optional[float]
    net_salary:     Optional[float]
    pt_amount:      Optional[float]
    ot_rate:        Optional[float]
    payment_method: Optional[PaymentMethodEnum]
    effective_from: date
    effective_to:   Optional[date]
    created_at:     Optional[datetime]
    model_config = {"from_attributes": True}