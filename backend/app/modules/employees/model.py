from sqlalchemy import Column, Integer, String, Date, Text, Enum, ForeignKey, TIMESTAMP
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base
from app.core.enums import (
    GenderEnum, MaritalStatusEnum, EmployeeCategoryEnum,
    WorkingStatusEnum, EmployeeStatusEnum
)

class Employee(Base):
    __tablename__ = "employees"

    employee_id             = Column(Integer, primary_key=True, autoincrement=True)
    employee_code           = Column(String(20), unique=True, nullable=False)
    employee_name           = Column(String(150), nullable=False)
    name_as_per_aadhar      = Column(String(150), nullable=False)
    gender                  = Column(Enum(GenderEnum), nullable=False)
    dob                     = Column(Date, nullable=True)
    marital_status          = Column(Enum(MaritalStatusEnum), nullable=True)
    blood_group             = Column(String(5), nullable=True)
    phone_number            = Column(String(15), nullable=False)
    email_id                = Column(String(150), nullable=True)
    aadhar_number           = Column(String(12), unique=True, nullable=True)
    pan_no                  = Column(String(10), unique=True, nullable=True)
    address                 = Column(Text, nullable=True)
    city                    = Column(String(100), nullable=True)
    state                   = Column(String(100), nullable=True)
    pincode                 = Column(String(6), nullable=True)
    photo_url               = Column(String(255), nullable=True)

    department_id           = Column(Integer, ForeignKey("departments.department_id", ondelete="SET NULL"), nullable=True)
    designation_id          = Column(Integer, ForeignKey("designations.designation_id", ondelete="SET NULL"), nullable=True)
    location_id             = Column(Integer, ForeignKey("locations.location_id", ondelete="SET NULL"), nullable=True)
    level_id                = Column(Integer, ForeignKey("levels.level_id", ondelete="SET NULL"), nullable=True)

    employee_category       = Column(Enum(EmployeeCategoryEnum), nullable=False)
    doj                     = Column(Date, nullable=False)
    working_status          = Column(Enum(WorkingStatusEnum), default=WorkingStatusEnum.active)
    employee_status         = Column(Enum(EmployeeStatusEnum), default=EmployeeStatusEnum.probation)
    last_working_date       = Column(Date, nullable=True)

    emergency_contact_name  = Column(String(150), nullable=True)
    emergency_contact_phone = Column(String(15), nullable=True)

    created_at              = Column(TIMESTAMP, server_default=func.now())
    updated_at              = Column(TIMESTAMP, server_default=func.now(), onupdate=func.now())

    # Relationships
    department              = relationship("Department",  foreign_keys=[department_id])
    designation             = relationship("Designation", foreign_keys=[designation_id])
    location                = relationship("Location",    foreign_keys=[location_id])
    level                   = relationship("Level",       foreign_keys=[level_id])
    salary                  = relationship("EmployeeSalary",     back_populates="employee", cascade="all, delete")
    bank                    = relationship("EmployeeBank",        back_populates="employee", cascade="all, delete")
    compliance              = relationship("EmployeeCompliance",  back_populates="employee", cascade="all, delete")
    shifts                  = relationship("EmployeeShift",       back_populates="employee", cascade="all, delete")
    documents               = relationship("EmployeeDocument",    back_populates="employee", cascade="all, delete")