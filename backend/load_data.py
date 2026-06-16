import pandas as pd
from sqlalchemy import create_engine
from dotenv import load_dotenv
import os

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_engine(DATABASE_URL)

# Load CSV files
tickets = pd.read_csv("../data/raw/enterprise_support_tickets.csv")

employees = pd.read_csv("../data/raw/employee_operations.csv")

orders = pd.read_csv("../data/raw/ecommerce_orders.csv")

fraud = pd.read_csv("../data/raw/banking_fraud_detection.csv")

# Optional date conversion
tickets["Created_Date"] = pd.to_datetime(
    tickets["Created_Date"]
)

# Insert into PostgreSQL
tickets.to_sql(
    "tickets",
    engine,
    if_exists="append",
    index=False
)

employees.to_sql(
    "employees",
    engine,
    if_exists="append",
    index=False
)

orders.to_sql(
    "orders",
    engine,
    if_exists="append",
    index=False
)

fraud.to_sql(
    "fraud_detection",
    engine,
    if_exists="append",
    index=False
)

print("CSV data loaded successfully")