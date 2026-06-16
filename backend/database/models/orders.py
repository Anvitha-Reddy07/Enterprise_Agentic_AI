from sqlalchemy import Column, Integer, String, Float
from database.db import Base

class Orders(Base):
    __tablename__ = "orders"

    Order_ID = Column(Integer, primary_key=True, index=True)

    Product = Column(String)

    Region = Column(String)

    Sales_Amount = Column(Float)

    Refund_Status = Column(String)

    Delivery_Days = Column(Integer)