from sqlalchemy.orm import Session

from database.models.tickets import Ticket
from database.models.employee import Employee
from database.models.fraud import Fraud


def run_workflows(db: Session):

    actions = []

    # ==================================
    # Ticket Escalation Workflow
    # ==================================

    high_priority_tickets = db.query(Ticket).filter(
        Ticket.Priority == "High",
        Ticket.Status == "Open"
    ).all()

    for ticket in high_priority_tickets:

        actions.append({

            "type": "Ticket Escalation",

            "id": ticket.Ticket_ID,

            "action": "Escalate Ticket",

            "message":
            f"Ticket {ticket.Ticket_ID} requires escalation"
        })

    # ==================================
    # Employee Productivity Workflow
    # ==================================

    low_productivity = db.query(Employee).filter(
        Employee.Productivity_Score < 60
    ).all()

    for employee in low_productivity:

        actions.append({

            "type": "Employee Alert",

            "id": employee.Employee_ID,

            "action": "Manager Review",

            "message":
            f"Employee {employee.Employee_ID} productivity is below threshold"
        })

    # ==================================
    # Fraud Detection Workflow
    # ==================================

    high_risk_transactions = db.query(Fraud).filter(
        Fraud.Fraud_Risk_Score > 80
    ).all()

    for fraud in high_risk_transactions:

        actions.append({

            "type": "Fraud Alert",

            "id": fraud.Transaction_ID,

            "action": "Freeze Transaction",

            "message":
            f"Transaction {fraud.Transaction_ID} is high risk"
        })

    # ==================================
    # Summary
    # ==================================

    return {

        "total_actions": len(actions),

        "ticket_escalations":
        len(high_priority_tickets),

        "employee_alerts":
        len(low_productivity),

        "fraud_alerts":
        len(high_risk_transactions),

        "actions":
        actions
    }