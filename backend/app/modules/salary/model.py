from sqlalchemy import Column, Integer, Numeric, String, Date, Enum, ForeignKey, TIMESTAMP
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base
from app.core.enums import PaymentMethodEnum

class EmployeeSalary(Base):
    __tablename__ = "employee_salary"

    salary_id      = Column(Integer, primary_key=True, autoincrement=True)
    employee_id    = Column(Integer, ForeignKey("employees.employee_id", ondelete="CASCADE"), nullable=False)
    monthly_ctc    = Column(Numeric(12, 2), nullable=False)
    basic_salary   = Column(Numeric(12, 2), nullable=True)
    hra            = Column(Numeric(12, 2), nullable=True)
    allowances     = Column(Numeric(12, 2), nullable=True)
    gross_salary   = Column(Numeric(12, 2), nullable=True)
    tds_amount     = Column(Numeric(12, 2), default=0)
    net_salary     = Column(Numeric(12, 2), nullable=True)
    pt_amount      = Column(Numeric(8, 2),  default=0)
    ot_rate        = Column(Numeric(8, 2),  default=0)
    payment_method = Column(Enum(PaymentMethodEnum), default=PaymentMethodEnum.bank_transfer)
    effective_from = Column(Date, nullable=False)
    effective_to   = Column(Date, nullable=True)
    created_at     = Column(TIMESTAMP, server_default=func.now())

    employee = relationship("Employee", back_populates="salary")