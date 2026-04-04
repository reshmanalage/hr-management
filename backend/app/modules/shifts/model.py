from sqlalchemy import Column, Integer, String, Time, Numeric, Date, ForeignKey, TIMESTAMP
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base

class Shift(Base):
    __tablename__ = "shifts"

    shift_id            = Column(Integer, primary_key=True, autoincrement=True)
    shift_name          = Column(String(100), nullable=False)
    shift_in_time       = Column(Time, nullable=False)
    shift_out_time      = Column(Time, nullable=False)
    duty_hours          = Column(Numeric(4, 2), nullable=False)
    break_duration_mins = Column(Integer, default=0)
    weekly_off_day      = Column(String(20), default="Sunday")
    created_at          = Column(TIMESTAMP, server_default=func.now())

    assignments = relationship("EmployeeShift", back_populates="shift", cascade="all, delete")

class EmployeeShift(Base):
    __tablename__ = "employee_shifts"

    id             = Column(Integer, primary_key=True, autoincrement=True)
    employee_id    = Column(Integer, ForeignKey("employees.employee_id", ondelete="CASCADE"), nullable=False)
    shift_id       = Column(Integer, ForeignKey("shifts.shift_id",       ondelete="CASCADE"), nullable=False)
    effective_from = Column(Date, nullable=False)
    effective_to   = Column(Date, nullable=True)
    created_at     = Column(TIMESTAMP, server_default=func.now())

    employee = relationship("Employee",  back_populates="shifts")
    shift    = relationship("Shift",     back_populates="assignments")