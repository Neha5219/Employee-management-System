from sqlalchemy.orm import Session
from models import Employee
from schemas import EmployeeCreate

def create_employee(db: Session, emp: EmployeeCreate):
    db_emp = Employee(**emp.dict())
    db.add(db_emp)
    db.commit()
    db.refresh(db_emp)
    return db_emp

def get_employees(db: Session):
    return db.query(Employee).all()

def get_employee_by_id(db: Session, emp_id: int):
    return db.query(Employee).filter(Employee.id == emp_id).first()

def delete_employee(db: Session, emp_id: int):
    emp = db.query(Employee).filter(Employee.id == emp_id).first()
    if emp:
        db.delete(emp)
        db.commit()
    return emp

def update_employee(db: Session, emp_id: int, emp_data: EmployeeCreate):
    emp = db.query(Employee).filter(Employee.id == emp_id).first()
    if emp:
        for key, value in emp_data.dict().items():
            setattr(emp, key, value)
        db.commit()
        db.refresh(emp)
    return emp
