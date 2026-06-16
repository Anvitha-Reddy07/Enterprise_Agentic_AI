from sqlalchemy import Column, Integer, String, Float, DateTime
from database.db import Base

class Ticket(Base):
    __tablename__ = "tickets"

    Ticket_ID = Column(Integer, primary_key=True, index=True)
    Customer_ID = Column(Integer, index=True)
    Region = Column(String)
    Issue_Type = Column(String)
    Priority = Column(String)
    Status = Column(String)
    Resolution_Time_Hours = Column(Float)
    Created_Date = Column(DateTime)