from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database.session import get_db
from database.models.tickets import Ticket
from authentication.oauth2 import get_current_user

router = APIRouter(tags=["Ticket Retrieval"])

# Retrieve Tickets By Region
@router.get("/tickets/region/{region}")
def get_tickets_by_region(
        region: str,
        current_user = Depends(get_current_user),
        db: Session = Depends(get_db)
):

    tickets = db.query(Ticket).filter(
        Ticket.Region == region
    ).all()

    return tickets

# High Priority Tickets
@router.get("/tickets/high-priority")
def get_high_priority_tickets(
        current_user = Depends(get_current_user),
        db: Session = Depends(get_db)
):

    tickets = db.query(Ticket).filter(
        Ticket.Priority == "High"
    ).all()

    return tickets

# Open Tickets
@router.get("/tickets/open")
def get_open_tickets(
        current_user = Depends(get_current_user),
        db: Session = Depends(get_db)
):

    tickets = db.query(Ticket).filter(
        Ticket.Status == "Open"
    ).all()

    return tickets