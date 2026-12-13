from sqlalchemy.orm import Session
import models
import schema


def get_employees(db: Session):
    return db.query(models.Employee).all()


def get_employee_by_id(db: Session, emp_id: int):
    return db.query(models.Employee).filter(
        models.Employee.EmployeeId == emp_id
    ).first()


def create_employee(db: Session, employee: schema.EmployeeCreate):
    db_employee = models.Employee(
        FirstName=employee.FirstName,
        LastName=employee.LastName,
        Email=employee.Email,
        salary=employee.Salary
    )
    db.add(db_employee)
    db.commit()
    db.refresh(db_employee)
    return db_employee


def update_employee(
    db: Session,
    emp_id: int,
    employee: schema.EmployeeCreate
):
    db_employee = db.query(models.Employee).filter(
        models.Employee.EmployeeId == emp_id
    ).first()

    if db_employee:
        db_employee.FirstName = employee.FirstName
        db_employee.Email = employee.Email
        db_employee.salary = employee.Salary
        db.commit()
        db.refresh(db_employee)

    return db_employee


def delete_employee(db: Session, emp_id: int):
    db_employee = db.query(models.Employee).filter(
        models.Employee.EmployeeId == emp_id
    ).first()

    if db_employee:
        db.delete(db_employee)
        db.commit()

    return db_employee