from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

import models
import schema
import crud
from database import engine, SessionLocal

models.Base.metadata.create_all(bind=engine)

app = FastAPI()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.post("/employees/", response_model=schema.EmployeeResponse)
def create_employee(
    employee: schema.EmployeeCreate,
    db: Session = Depends(get_db)
):
    return crud.create_employee(db=db, employee=employee)


@app.get("/employees/", response_model=list[schema.EmployeeResponse])
def get_employees(db: Session = Depends(get_db)):
    return crud.get_employees(db)


@app.get("/employees/{emp_id}", response_model=schema.EmployeeResponse)
def get_employee(emp_id: int, db: Session = Depends(get_db)):
    employee = crud.get_employee_by_id(db, emp_id)
    if not employee:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )
    return employee


@app.put("/employees/{emp_id}", response_model=schema.EmployeeResponse)
def update_employee(
    emp_id: int,
    employee: schema.EmployeeCreate,
    db: Session = Depends(get_db)
):
    updated_employee = crud.update_employee(db, emp_id, employee)
    if not updated_employee:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )
    return updated_employee


@app.delete("/employees/{emp_id}")
def delete_employee(emp_id: int, db: Session = Depends(get_db)):
    deleted_employee = crud.delete_employee(db, emp_id)
    if not deleted_employee:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )
    return {"message": "Employee deleted successfully"}