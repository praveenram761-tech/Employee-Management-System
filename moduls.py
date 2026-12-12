from sqlalchemy import Column, Integer, String, Date,Identity, Float
from database import Base;

class EmployeeModel(Base):
    __tablename__ = "employees"

    id = Column(Integer, Identity(start=1), primary_key=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True,nullable=False)
    department = Column(String, nullable=False)
    designation = Column(String, nullable=False)
    date_of_joining = Column(Date, nullable=False)
    salary = Column(Float, nullable=False)
    age= Column(Integer, nullable=True)