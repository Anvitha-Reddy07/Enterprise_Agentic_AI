from sqlalchemy import Column, Integer, String, Float
from database.db import Base

class Fraud(Base):
    __tablename__ = "fraud_detection"

    Transaction_ID = Column(Integer, primary_key=True, index=True)

    Transaction_Amount = Column(Float)

    Fraud_Risk_Score = Column(Float)

    Payment_Status = Column(String)

    Region = Column(String)