from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session

from database.session import get_db

from services.forecasting_service import (
    ticket_forecast,
    employee_forecast,
    fraud_forecast
)

from agents.forecasting_agent import forecasting_agent

router = APIRouter(tags=["Forecasting"])


@router.get("/forecasting/tickets")
def ticket_prediction(
    db: Session = Depends(get_db)
):
    return ticket_forecast(db)


@router.get("/forecasting/employees")
def employee_prediction(
    db: Session = Depends(get_db)
):
    return employee_forecast(db)


@router.get("/forecasting/fraud")
def fraud_prediction(
    db: Session = Depends(get_db)
):
    return fraud_forecast(db)


class ForecastRequest(BaseModel):
    question: str


@router.post("/forecasting/copilot")
def forecast_copilot(
    req: ForecastRequest,
    db: Session = Depends(get_db)
):

    answer = forecasting_agent(
        req.question,
        db
    )

    return {
        "answer": answer
    }