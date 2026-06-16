from database.db import engine, Base

from database.models.tickets import Ticket
from database.models.employee import Employee
from database.models.orders import Orders
from database.models.fraud import Fraud

Base.metadata.create_all(bind=engine)
print("All tables created successfuly")