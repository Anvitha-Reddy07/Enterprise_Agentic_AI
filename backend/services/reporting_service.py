from sqlalchemy.orm import Session

from database.models.tickets import Ticket
from database.models.employee import Employee
from database.models.fraud import Fraud
from database.models.orders import Orders


def generate_report(db: Session):

    # Ticket Metrics
    total_tickets = db.query(Ticket).count()

    open_tickets = db.query(Ticket).filter(
        Ticket.Status == "Open"
    ).count()

    closed_tickets = db.query(Ticket).filter(
        Ticket.Status == "Closed"
    ).count()

    in_progress_tickets = db.query(Ticket).filter(
        Ticket.Status == "In Progress"
    ).count()

    escalated_tickets = db.query(Ticket).filter(
        Ticket.Status == "Escalated"
    ).count()

    # Employee Metrics
    total_employees = db.query(Employee).count()

    low_productivity = db.query(Employee).filter(
        Employee.Productivity_Score <= 60
    ).count()

    # Order Metrics
    total_orders = db.query(Orders).count()

    refunded_orders = db.query(Orders).filter(
        Orders.Refund_Status == "Yes"
    ).count()

    # Fraud Metrics
    high_risk_fraud = db.query(Fraud).filter(
        Fraud.Fraud_Risk_Score > 80
    ).count()

    # Executive Insights
    insights = []

    if open_tickets > 50:
        insights.append(
            f"High ticket workload detected with {open_tickets} open tickets."
        )
    else:
        insights.append(
            "Ticket workload remains manageable."
        )

    if escalated_tickets > 30:
        insights.append(
            f"{escalated_tickets} tickets have been escalated and require immediate review."
        )

    if low_productivity > 10:
        insights.append(
            f"{low_productivity} employees are below productivity threshold."
        )
    else:
        insights.append(
            "Employee productivity remains stable."
        )

    if high_risk_fraud > 10:
        insights.append(
            f"{high_risk_fraud} high-risk transactions detected."
        )
    else:
        insights.append(
            "Fraud activity remains under control."
        )

    if refunded_orders > 20:
        insights.append(
            f"{refunded_orders} refunded orders detected. Review customer experience."
        )

    # Recommendations
    recommendations = []

    if open_tickets > 50:
        recommendations.append(
            "Increase support staffing."
        )

    if escalated_tickets > 30:
        recommendations.append(
            "Review escalation handling process."
        )

    if low_productivity > 10:
        recommendations.append(
            "Conduct employee performance review."
        )

    if high_risk_fraud > 10:
        recommendations.append(
            "Increase fraud monitoring."
        )

    if refunded_orders > 20:
        recommendations.append(
            "Investigate refund causes."
        )

    return {

        "ticket_summary": {
            "total_tickets": total_tickets,
            "open_tickets": open_tickets,
            "closed_tickets": closed_tickets,
            "in_progress_tickets": in_progress_tickets,
            "escalated_tickets": escalated_tickets
        },

        "employee_summary": {
            "total_employees": total_employees,
            "low_productivity": low_productivity
        },

        "order_summary": {
            "total_orders": total_orders,
            "refunded_orders": refunded_orders
        },

        "fraud_summary": {
            "high_risk_transactions": high_risk_fraud
        },

        "executive_summary": insights,

        "recommendations": recommendations
    }