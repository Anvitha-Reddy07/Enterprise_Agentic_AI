from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from authentication.oauth2 import get_current_user

from database.session import get_db
from database.models.orders import Orders

router = APIRouter()

@router.get("/orders")
def get_orders(
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    orders = db.query(Orders).all()

    return orders