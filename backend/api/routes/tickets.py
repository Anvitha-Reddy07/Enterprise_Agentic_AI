from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from authentication.oauth2 import get_current_user

from database.session import get_db
from database.models.tickets import Ticket

router = APIRouter()

@router.get("/tickets")
def get_tickets(
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    tickets = db.query(Ticket).all()

    return tickets