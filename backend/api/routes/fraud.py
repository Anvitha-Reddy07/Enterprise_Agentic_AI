from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from authentication.oauth2 import get_current_user

from database.session import get_db
from database.models.fraud import Fraud

router = APIRouter()

@router.get("/fraud")
def get_fraud(
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    fraud = db.query(Fraud).all()

    return fraud