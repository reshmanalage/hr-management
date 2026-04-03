from enum import Enum

class GenderEnum(str, Enum):
    male   = "Male"
    female = "Female"
    other  = "Other"

class MaritalStatusEnum(str, Enum):
    single   = "Single"
    married  = "Married"
    divorced = "Divorced"
    widowed  = "Widowed"

class EmployeeCategoryEnum(str, Enum):
    permanent  = "Permanent"
    contract   = "Contract"
    trainee    = "Trainee"
    probation  = "Probation"
    part_time  = "Part-Time"

class WorkingStatusEnum(str, Enum):
    active     = "Active"
    inactive   = "Inactive"
    on_leave   = "On Leave"
    absconding = "Absconding"

class EmployeeStatusEnum(str, Enum):
    confirmed     = "Confirmed"
    probation     = "Probation"
    trainee       = "Trainee"
    notice_period = "Notice Period"
    resigned      = "Resigned"
    terminated    = "Terminated"

class PaymentMethodEnum(str, Enum):
    bank_transfer = "Bank Transfer"
    cash          = "Cash"
    cheque        = "Cheque"

class AccountTypeEnum(str, Enum):
    savings = "Savings"
    current = "Current"