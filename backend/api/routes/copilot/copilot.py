from fastapi import APIRouter
from pydantic import BaseModel

from database.session import SessionLocal

from agents.copilot_agent import (
    enterprise_copilot
)

router = APIRouter()

class QuestionRequest(BaseModel):
    question: str

@router.post("/copilot")
def copilot(req: QuestionRequest):

    db = SessionLocal()

    try:

        answer = enterprise_copilot(
            req.question,
            db
        )
        print(type(answer))
        print(answer)
        return answer

    finally:
        db.close()