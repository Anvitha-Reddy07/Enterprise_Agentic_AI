from sqlalchemy.orm import Session

#Ticket Analytics
from database.models.tickets import Ticket

def ticket_summary(db: Session):

    total_tickets = db.query(Ticket).count()

    open_tickets = db.query(Ticket).filter(
        Ticket.Status == "Open"
    ).count()

    closed_tickets = db.query(Ticket).filter(
        Ticket.Status == "Closed"
    ).count()
    in_progress = db.query(Ticket).filter(
        Ticket.Status == "In Progress"
    ).count()

    escalated = db.query(Ticket).filter(
        Ticket.Status == "Escalated"
    ).count()

    return {
        "total_tickets": total_tickets,
        "open_tickets": open_tickets,
        "closed_tickets": closed_tickets,
        "in_progress_tickets": in_progress,
        "escalated_tickets": escalated
    }

#Employee Analytics
from database.models.employee import Employee

def employee_summary(db: Session):

    total_employees = db.query(Employee).count()

    low_productivity = db.query(Employee).filter(
        Employee.Productivity_Score <= 60
    ).count()

    high_escalation = db.query(Employee).filter(
        Employee.Escalation_Count > 5
    ).count()

    return {
        "total_employees": total_employees,
        "low_productivity_employees": low_productivity,
        "high_escalation_employees": high_escalation
    }

#Order Analytics
from database.models.orders import Orders

def order_summary(db: Session):

    total_orders = db.query(Orders).count()

    refund_orders = db.query(Orders).filter(
        Orders.Refund_Status == "Yes"
    ).count()

    return {
        "total_orders": total_orders,
        "refund_orders": refund_orders
    }

#Fraud Analytics
from database.models.fraud import Fraud

def fraud_summary(db: Session):

    total_transactions = db.query(Fraud).count()

    high_risk = db.query(Fraud).filter(
        Fraud.Fraud_Risk_Score > 80
    ).count()

    return {
        "total_transactions": total_transactions,
        "high_risk_transactions": high_risk
    }