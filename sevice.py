# from fastapi import Depends, FastAPI
from database import SessionLocal, engine, Base
from schemas import Employee as EmployeeModel, EmployeeCreate
from sqlalchemy.orm import Session
from fastapi import HTTPException
from moduls import EmployeeModel
import random
def create_employee(db: Session, employee: EmployeeCreate):
    exiting_employee = db.query(EmployeeModel).filter(EmployeeModel.email == employee.email).first()
    if exiting_employee:
        raise HTTPException(status_code=400, detail="Email already registered")
    db_employee = EmployeeModel(
        name=employee.name,
        email=employee.email,
        department=employee.department,
        designation=employee.designation,
        date_of_joining=employee.date_of_joining,
        salary=employee.salary,
        age=employee.age
    )
    db.add(db_employee)
    db.commit()
    db.refresh(db_employee)
    
    return db_employee
    
def get_employee(db: Session, employee_id: int):
    db_employee = db.query(EmployeeModel).filter(EmployeeModel.id == employee_id).first()
    if db_employee is None:
        raise HTTPException(status_code=404, detail="Employee not found")
    return db_employee

def update_employee(db: Session, employee_id: int, employee: EmployeeCreate):
    db_employee = db.query(EmployeeModel).filter(EmployeeModel.id == employee_id).first()
    if db_employee is None:
        raise HTTPException(status_code=404, detail="Employee not found")
    
    db_employee.name = employee.name
    db_employee.email = employee.email
    db_employee.department = employee.department
    db_employee.designation = employee.designation
    db_employee.date_of_joining = employee.date_of_joining
    
    db.commit()
    db.refresh(db_employee)
    return db_employee

def delete_employee(db: Session, employee_id: int):
    db_employee = db.query(EmployeeModel).filter(EmployeeModel.id == employee_id).first()
    if db_employee is None:
        raise HTTPException(status_code=404, detail="Employee not found")
    
    db.delete(db_employee)
    db.commit()
    return {"message": "Employee deleted successfully"}

