from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from authentication.oauth2 import get_current_user

from database.session import get_db
from database.models.employee import Employee

router = APIRouter()

@router.get("/employees")
def get_employees(
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    employees = db.query(Employee).all()

    return employees