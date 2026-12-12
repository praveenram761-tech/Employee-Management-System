from pydantic import BaseModel, ConfigDict
from datetime import date

class EmployeeBase(BaseModel):
    name: str
    email: str
    department: str
    designation: str
    date_of_joining: date  # Use str for date representation in ISO format (YYYY-MM-DD)
    salary: float
    age: int |None=None
    model_config=ConfigDict(from_attributes=True)
class EmployeeCreate(EmployeeBase):
    pass

class Employee(EmployeeBase):
    id: int
    model_config = ConfigDict(from_attributes=True)