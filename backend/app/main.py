# from fastapi import FastAPI
# from fastapi.middleware.cors import CORSMiddleware

# from app.modules.employees.router import router as employee_router
# from app.modules.lookups.router   import router as lookups_router

# # Import all models so SQLAlchemy knows about them
# from app.modules.lookups.model   import Department, Designation, Location, Level
# from app.modules.employees.model import Employee
# from app.database import Base, engine

# # Create all tables automatically
# Base.metadata.create_all(bind=engine)

# app = FastAPI(
#     title="HR Management System",
#     description="Attendance & Salary Management API",
#     version="1.0.0"
# )

# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["http://localhost:5173"],
#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"],
# )

# app.include_router(employee_router, prefix="/api/v1")
# app.include_router(lookups_router,  prefix="/api/v1")

# @app.get("/")
# def root():
#     return {"message": "HR Management API is running"}

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.modules.employees.router  import router as employee_router
from app.modules.lookups.router    import router as lookups_router
from app.modules.compliance.router import router as compliance_router
from app.modules.salary.router     import router as salary_router
from app.modules.shifts.router     import router as shifts_router

from app.modules.lookups.model    import Department, Designation, Location, Level
from app.modules.employees.model  import Employee
from app.modules.compliance.model import EmployeeCompliance
from app.modules.salary.model     import EmployeeSalary
from app.modules.shifts.model     import Shift, EmployeeShift
from app.database import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="HR Management System",
    description="Attendance & Salary Management API",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(employee_router,   prefix="/api/v1")
app.include_router(lookups_router,    prefix="/api/v1")
app.include_router(compliance_router, prefix="/api/v1")
app.include_router(salary_router,     prefix="/api/v1")
app.include_router(shifts_router,     prefix="/api/v1")

@app.get("/")
def root():
    return {"message": "HR Management API is running"}