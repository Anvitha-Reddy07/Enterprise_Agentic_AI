from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database.session import get_db
from database.models.employee import Employee
from authentication.oauth2 import get_current_user

router = APIRouter(tags=["Employee Retrieval"])

#Low Productivity Employees
@router.get("/employees/low-productivity")
def low_productivity(
        current_user = Depends(get_current_user),
        db: Session = Depends(get_db)
):

    employees = db.query(Employee).filter(
        Employee.Productivity_Score <=60
    ).all()

    return employees

#High Escalation Employees
@router.get("/employees/high-escalation")
def high_escalation(
        current_user = Depends(get_current_user),
        db: Session = Depends(get_db)
):

    employees = db.query(Employee).filter(
        Employee.Escalation_Count > 5
    ).all()

    return employees