from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database.session import get_db

from authentication.oauth2 import (
    get_current_user
)

from agents.reporting_agent import (
    reporting_agent
)

router = APIRouter(
    tags=["Reporting Agent"]
)


@router.get("/report")
def report(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    return reporting_agent(db)