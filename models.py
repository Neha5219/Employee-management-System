from sqlalchemy import Column, String, Integer
from database import Base

class Employee(Base):
    __tablename__ = "employees"

    id = Column(Integer, primary_key=True, index=True)
    dept = Column(String)
    name = Column(String)
    designation = Column(String)
    email = Column(String)
    address = Column(String)
    married = Column(String)
    dob = Column(String)
    doj = Column(String)
    idproof_type = Column(String)
    idproof = Column(String)
    gender = Column(String)
    phone = Column(String)
    country = Column(String)
    salary = Column(String)
