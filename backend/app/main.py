from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.modules.employees.router import router as employee_router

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

app.include_router(employee_router, prefix="/api/v1")

@app.get("/")
def root():
    return {"message": "HR Management API is running"}