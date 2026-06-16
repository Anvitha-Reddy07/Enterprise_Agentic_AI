from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database.session import get_db
from authentication.oauth2 import get_current_user

from services.analytics_service import (
    ticket_summary,
    employee_summary,
    order_summary,
    fraud_summary
)

from services.decision_service import (
    ticket_decision,
    employee_decision,
    order_decision,
    fraud_decision
)

router = APIRouter(tags=["Decision Agent"])

@router.get("/decision/tickets")
def ticket_recommendation(
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    analytics = ticket_summary(db)

    return ticket_decision(analytics)

@router.get("/decision/employees")
def employee_recommendation(
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    analytics = employee_summary(db)

    return employee_decision(analytics)

@router.get("/decision/orders")
def order_recommendation(
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    analytics = order_summary(db)

    return order_decision(analytics)

@router.get("/decision/fraud")
def fraud_recommendation(
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    analytics = fraud_summary(db)

    return fraud_decision(analytics)

@router.get("/decision/all")
def all_recommendations(
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    return {

        "ticket_decision":
            ticket_decision(
                ticket_summary(db)
            ),

        "employee_decision":
            employee_decision(
                employee_summary(db)
            ),

        "order_decision":
            order_decision(
                order_summary(db)
            ),

        "fraud_decision":
            fraud_decision(
                fraud_summary(db)
            )
    }