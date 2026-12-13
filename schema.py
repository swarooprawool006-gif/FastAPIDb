from pydantic import BaseModel


class EmployeeCreate(BaseModel):
    FirstName: str
    LastName: str
    Email: str
    Salary: float


class EmployeeResponse(BaseModel):
    EmployeeId: int
    FirstName: str
    LastName: str
    Email: str
    salary: float

    class Config:
        from_attributes = True