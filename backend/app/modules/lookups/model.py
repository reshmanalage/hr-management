from sqlalchemy import Column, Integer, String, TIMESTAMP
from sqlalchemy.sql import func
from app.database import Base

class Department(Base):
    __tablename__ = "departments"
    department_id   = Column(Integer, primary_key=True, autoincrement=True)
    department_name = Column(String(100), nullable=False)
    department_code = Column(String(20), nullable=False, unique=True)
    created_at      = Column(TIMESTAMP, server_default=func.now())

class Designation(Base):
    __tablename__ = "designations"
    designation_id   = Column(Integer, primary_key=True, autoincrement=True)
    designation_name = Column(String(100), nullable=False)
    designation_code = Column(String(20), nullable=False, unique=True)
    created_at       = Column(TIMESTAMP, server_default=func.now())

class Location(Base):
    __tablename__ = "locations"
    location_id   = Column(Integer, primary_key=True, autoincrement=True)
    location_name = Column(String(100), nullable=False)
    city          = Column(String(100), nullable=True)
    state         = Column(String(100), nullable=True)
    created_at    = Column(TIMESTAMP, server_default=func.now())

class Level(Base):
    __tablename__ = "levels"
    level_id   = Column(Integer, primary_key=True, autoincrement=True)
    level_name = Column(String(100), nullable=False)
    level_code = Column(String(20), nullable=False, unique=True)
    created_at = Column(TIMESTAMP, server_default=func.now())