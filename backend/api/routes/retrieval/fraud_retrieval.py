from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database.session import get_db
from database.models.fraud import Fraud
from authentication.oauth2 import get_current_user

router = APIRouter(tags=["Fraud Retrieval"])

#High Risk Transactions
@router.get("/fraud/high-risk")
def high_risk(
        current_user = Depends(get_current_user),
        db: Session = Depends(get_db)
):

    transactions = db.query(Fraud).filter(
        Fraud.Fraud_Risk_Score > 80
    ).all()

    return transactions
#