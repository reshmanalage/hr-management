from sqlalchemy import Column, Integer, String, Boolean, Numeric, ForeignKey, TIMESTAMP
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base

class EmployeeCompliance(Base):
    __tablename__ = "employee_compliance"

    compliance_id    = Column(Integer, primary_key=True, autoincrement=True)
    employee_id      = Column(Integer, ForeignKey("employees.employee_id", ondelete="CASCADE"), nullable=False, unique=True)
    pf_eligibility   = Column(Boolean, default=False)
    pf_no            = Column(String(22), nullable=True)
    uan_no           = Column(String(12), nullable=True)
    esic_eligibility = Column(Boolean, default=False)
    esic_no          = Column(String(17), nullable=True)
    lwf_eligibility  = Column(Boolean, default=False)
    lwf_amount       = Column(Numeric(8, 2), default=0)
    pt_state         = Column(String(50), nullable=True)
    created_at       = Column(TIMESTAMP, server_default=func.now())
    updated_at       = Column(TIMESTAMP, server_default=func.now(), onupdate=func.now())

    employee = relationship("Employee", back_populates="compliance")