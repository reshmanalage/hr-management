from pydantic import BaseModel
from typing import Optional
from datetime import time, date, datetime

class ShiftCreate(BaseModel):
    shift_name:          str
    shift_in_time:       time
    shift_out_time:      time
    duty_hours:          float
    break_duration_mins: int   = 0
    weekly_off_day:      str   = "Sunday"

class ShiftUpdate(BaseModel):
    shift_name:          Optional[str]   = None
    shift_in_time:       Optional[time]  = None
    shift_out_time:      Optional[time]  = None
    duty_hours:          Optional[float] = None
    break_duration_mins: Optional[int]   = None
    weekly_off_day:      Optional[str]   = None

class ShiftResponse(BaseModel):
    shift_id:            int
    shift_name:          str
    shift_in_time:       time
    shift_out_time:      time
    duty_hours:          float
    break_duration_mins: int
    weekly_off_day:      str
    created_at:          Optional[datetime]
    model_config = {"from_attributes": True}

class EmployeeShiftCreate(BaseModel):
    employee_id:    int
    shift_id:       int
    effective_from: date
    effective_to:   Optional[date] = None

class EmployeeShiftResponse(BaseModel):
    id:             int
    employee_id:    int
    shift_id:       int
    effective_from: date
    effective_to:   Optional[date]
    created_at:     Optional[datetime]
    model_config = {"from_attributes": True}