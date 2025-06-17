from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from schemas import EmployeeCreate, EmployeeOut
from database import SessionLocal
import crud
from typing import List

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=EmployeeOut)
def add_employee(emp: EmployeeCreate, db: Session = Depends(get_db)):
    return crud.create_employee(db, emp)

@router.get("/", response_model=List[EmployeeOut])
def read_employees(db: Session = Depends(get_db)):
    return crud.get_employees(db)

@router.get("/{emp_id}", response_model=EmployeeOut)
def read_employee(emp_id: int, db: Session = Depends(get_db)):
    emp = crud.get_employee_by_id(db, emp_id)
    if not emp:
        raise HTTPException(status_code=404, detail="Employee not found")
    return emp

@router.delete("/{emp_id}")
def remove_employee(emp_id: int, db: Session = Depends(get_db)):
    emp = crud.delete_employee(db, emp_id)
    if not emp:
        raise HTTPException(status_code=404, detail="Employee not found")
    return {"message": "Deleted successfully"}

@router.put("/{emp_id}", response_model=EmployeeOut)
def edit_employee(emp_id: int, emp: EmployeeCreate, db: Session = Depends(get_db)):
    updated = crud.update_employee(db, emp_id, emp)
    if not updated:
        raise HTTPException(status_code=404, detail="Employee not found")
    return updated
