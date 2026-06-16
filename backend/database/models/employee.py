from sqlalchemy import Column, Integer, String, Float
from database.db import Base

class Employee(Base):

    __tablename__ = "employees"

    Employee_ID = Column(
        Integer,
        primary_key=True,
        index=True
    )

    Email = Column(
        String,
        unique=True
    )

    Password = Column(String)

    Role = Column(String)

    Department = Column(String)

    Productivity_Score = Column(Float)

    Tickets_Handled = Column(Integer)

    Escalation_Count = Column(Integer)

    Work_Mode = Column(String)