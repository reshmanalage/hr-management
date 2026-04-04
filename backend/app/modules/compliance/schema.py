from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class ComplianceCreate(BaseModel):
    employee_id:      int
    pf_eligibility:   bool          = False
    pf_no:            Optional[str] = None
    uan_no:           Optional[str] = None
    esic_eligibility: bool          = False
    esic_no:          Optional[str] = None
    lwf_eligibility:  bool          = False
    lwf_amount:       float         = 0.0
    pt_state:         Optional[str] = None

class ComplianceUpdate(BaseModel):
    pf_eligibility:   Optional[bool]  = None
    pf_no:            Optional[str]   = None
    uan_no:           Optional[str]   = None
    esic_eligibility: Optional[bool]  = None
    esic_no:          Optional[str]   = None
    lwf_eligibility:  Optional[bool]  = None
    lwf_amount:       Optional[float] = None
    pt_state:         Optional[str]   = None

class ComplianceResponse(BaseModel):
    compliance_id:    int
    employee_id:      int
    pf_eligibility:   bool
    pf_no:            Optional[str]
    uan_no:           Optional[str]
    esic_eligibility: bool
    esic_no:          Optional[str]
    lwf_eligibility:  bool
    lwf_amount:       Optional[float]
    pt_state:         Optional[str]
    created_at:       Optional[datetime]
    updated_at:       Optional[datetime]
    model_config = {"from_attributes": True}