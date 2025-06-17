from pydantic import BaseModel

class EmployeeBase(BaseModel):
    dept: str
    name: str
    designation: str
    email: str
    address: str
    married: str
    dob: str
    doj: str
    idproof_type: str
    idproof: str
    gender: str
    phone: str
    country: str
    salary: str

class EmployeeCreate(EmployeeBase):
    pass

class EmployeeOut(EmployeeBase):
    id: int

    class Config:
        from_attributes = True
