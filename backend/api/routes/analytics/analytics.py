from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session

from database.session import get_db
from authentication.oauth2 import get_current_user

from services.analytics_service import (
    ticket_summary,
    employee_summary,
    order_summary,
    fraud_summary
)

from agents.analytics_agent import analytics_agent

router = APIRouter(tags=["Analytics"])


# ==========================
# Analytics Dashboard APIs
# ==========================

@router.get("/analytics/tickets")
def analytics_tickets(
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    return ticket_summary(db)


@router.get("/analytics/employees")
def analytics_employees(
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    return employee_summary(db)


@router.get("/analytics/orders")
def analytics_orders(
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    return order_summary(db)


@router.get("/analytics/fraud")
def analytics_fraud(
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    return fraud_summary(db)


# ==========================
# Analytics AI Copilot
# ==========================

class AnalyticsRequest(BaseModel):
    question: str


@router.post("/analytics/copilot")
def analytics_copilot(
    req: AnalyticsRequest,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    answer = analytics_agent(
        req.question,
        db
    )

    return {
        "answer": answer
    }

        