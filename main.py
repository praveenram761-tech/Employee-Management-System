from fastapi import Depends, FastAPI
from sqlalchemy.orm import Session

from database import SessionLocal, engine, Base
from schemas import Employee, EmployeeCreate
from moduls import EmployeeModel
from fastapi.middleware.cors import CORSMiddleware
from sevice import create_employee as create_employee_service
from sevice import update_employee as update_employee_service
from sevice import delete_employee as delete_employee_service


app = FastAPI()

Base.metadata.create_all(bind=engine)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Create employee

@app.post("/post/", response_model=Employee)
def create_employee(
    employee: EmployeeCreate,
    db: Session = Depends(get_db)
):
    return create_employee_service(db, employee)


# Get employee
@app.get("/get/",response_model=list[Employee])
def get_employee(db: Session = Depends(get_db)):
    employees = db.query(EmployeeModel).all()
    return employees
    


# Update employee
@app.put("/update/{employee_id}", response_model=Employee)
def update_employee(
    employee_id: int,
    employee: EmployeeCreate,
    db: Session = Depends(get_db)
):
    return update_employee_service(db, employee_id, employee)


# Delete employee
@app.delete("/delete/{employee_id}")
def delete_employee(
    employee_id: int,
    db: Session = Depends(get_db)
):
    return delete_employee_service(db, employee_id)
