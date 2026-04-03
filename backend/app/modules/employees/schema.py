from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import date, datetime
from app.core.enums import (
    GenderEnum, MaritalStatusEnum, EmployeeCategoryEnum,
    WorkingStatusEnum, EmployeeStatusEnum
)

class EmployeeCreate(BaseModel):
    employee_code:           str
    employee_name:           str
    name_as_per_aadhar:      str
    gender:                  GenderEnum
    dob:                     Optional[date]       = None
    marital_status:          Optional[MaritalStatusEnum] = None
    blood_group:             Optional[str]        = None
    phone_number:            str
    email_id:                Optional[EmailStr]   = None
    aadhar_number:           Optional[str]        = None
    pan_no:                  Optional[str]        = None
    address:                 Optional[str]        = None
    city:                    Optional[str]        = None
    state:                   Optional[str]        = None
    pincode:                 Optional[str]        = None
    department_id:           Optional[int]        = None
    designation_id:          Optional[int]        = None
    location_id:             Optional[int]        = None
    level_id:                Optional[int]        = None
    employee_category:       EmployeeCategoryEnum
    doj:                     date
    working_status:          Optional[WorkingStatusEnum]  = WorkingStatusEnum.active
    employee_status:         Optional[EmployeeStatusEnum] = EmployeeStatusEnum.probation
    last_working_date:       Optional[date]       = None
    emergency_contact_name:  Optional[str]        = None
    emergency_contact_phone: Optional[str]        = None

class EmployeeUpdate(BaseModel):
    employee_name:           Optional[str]        = None
    name_as_per_aadhar:      Optional[str]        = None
    gender:                  Optional[GenderEnum] = None
    dob:                     Optional[date]       = None
    marital_status:          Optional[MaritalStatusEnum] = None
    blood_group:             Optional[str]        = None
    phone_number:            Optional[str]        = None
    email_id:                Optional[EmailStr]   = None
    aadhar_number:           Optional[str]        = None
    pan_no:                  Optional[str]        = None
    address:                 Optional[str]        = None
    city:                    Optional[str]        = None
    state:                   Optional[str]        = None
    pincode:                 Optional[str]        = None
    department_id:           Optional[int]        = None
    designation_id:          Optional[int]        = None
    location_id:             Optional[int]        = None
    level_id:                Optional[int]        = None
    employee_category:       Optional[EmployeeCategoryEnum] = None
    doj:                     Optional[date]       = None
    working_status:          Optional[WorkingStatusEnum]    = None
    employee_status:         Optional[EmployeeStatusEnum]   = None
    last_working_date:       Optional[date]       = None
    emergency_contact_name:  Optional[str]        = None
    emergency_contact_phone: Optional[str]        = None

class EmployeeResponse(BaseModel):
    employee_id:             int
    employee_code:           str
    employee_name:           str
    name_as_per_aadhar:      str
    gender:                  GenderEnum
    dob:                     Optional[date]
    marital_status:          Optional[MaritalStatusEnum]
    blood_group:             Optional[str]
    phone_number:            str
    email_id:                Optional[str]
    aadhar_number:           Optional[str]
    pan_no:                  Optional[str]
    address:                 Optional[str]
    city:                    Optional[str]
    state:                   Optional[str]
    pincode:                 Optional[str]
    department_id:           Optional[int]
    designation_id:          Optional[int]
    location_id:             Optional[int]
    level_id:                Optional[int]
    employee_category:       EmployeeCategoryEnum
    doj:                     date
    working_status:          Optional[WorkingStatusEnum]
    employee_status:         Optional[EmployeeStatusEnum]
    last_working_date:       Optional[date]
    emergency_contact_name:  Optional[str]
    emergency_contact_phone: Optional[str]
    created_at:              Optional[datetime]
    updated_at:              Optional[datetime]

    model_config = {"from_attributes": True}