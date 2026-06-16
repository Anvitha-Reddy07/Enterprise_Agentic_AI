from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database.session import get_db
from database.models.orders import Orders
from authentication.oauth2 import get_current_user

router = APIRouter(tags=["Orders Retrieval"])

#Refund Orders
@router.get("/orders/refunds")
def refund_orders(
        current_user = Depends(get_current_user),
        db: Session = Depends(get_db)
):

    orders = db.query(Orders).filter(
        Orders.Refund_Status == "Yes"
    ).all()

    return orders

#Orders By Region
@router.get("/orders/region/{region}")
def orders_by_region(
        region: str,
        current_user = Depends(get_current_user),
        db: Session = Depends(get_db)
):

    orders = db.query(Orders).filter(
        Orders.Region == region
    ).all()

    return orders
