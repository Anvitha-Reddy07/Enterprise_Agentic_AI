from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database.session import get_db

from authentication.oauth2 import (
    get_current_user
)

from agents.workflow_agent import (
    workflow_agent
)

router = APIRouter(
    tags=["Workflow Automation"]
)


@router.get("/workflow")
def workflow(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    return workflow_agent(db)