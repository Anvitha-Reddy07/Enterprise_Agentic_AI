from langchain_groq import ChatGroq
from dotenv import load_dotenv

from services.analytics_service import (
    ticket_summary,
    employee_summary,
    order_summary,
    fraud_summary
)

load_dotenv()

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0
)


def analytics_agent(question, db, domain):

    if domain == "ticket":

        data = ticket_summary(db)

        prompt = f"""
You are a Ticket Operations Analyst.

Ticket Data:
{data}

Question:
{question}

Provide:
1. Ticket Performance Summary
2. Risks
3. Insights

ONLY discuss ticket data.
Do NOT mention employees, orders, or fraud.
"""

    elif domain == "employee":

        data = employee_summary(db)

        prompt = f"""
You are an Employee Performance Analyst.

Employee Data:
{data}

Question:
{question}

Provide:
1. Employee Performance Summary
2. Risks
3. Insights

ONLY discuss employee data.
"""

    elif domain == "order":

        data = order_summary(db)

        prompt = f"""
You are an Order Operations Analyst.

Order Data:
{data}

Question:
{question}

Provide:
1. Order Performance Summary
2. Risks
3. Insights

ONLY discuss order data.
"""

    elif domain == "fraud":

        data = fraud_summary(db)

        prompt = f"""
You are a Fraud Risk Analyst.

Fraud Data:
{data}

Question:
{question}

Provide:
1. Fraud Summary
2. Risks
3. Insights

ONLY discuss fraud data.
"""
    else:
        # "enterprise" or any unrecognized domain -> cross-domain view
        ticket_data = ticket_summary(db)
        employee_data = employee_summary(db)
        order_data = order_summary(db)
        fraud_data = fraud_summary(db)

        prompt = f"""
You are an Enterprise Operations Analyst.

Ticket Data:
{ticket_data}

Employee Data:
{employee_data}

Order Data:
{order_data}

Fraud Data:
{fraud_data}

Question:
{question}

Provide:
1. Cross-domain Performance Summary
2. Key Risks
3. Insights
"""

    response = llm.invoke(prompt)
    return response.content
    