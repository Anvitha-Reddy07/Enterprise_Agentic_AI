from services.analytics_service import (
    ticket_summary,
    employee_summary,
    order_summary,
    fraud_summary
)

from services.decision_service import (
    ticket_decision,
    employee_decision,
    order_decision,
    fraud_decision
)


def decision_agent(db):

    tickets = ticket_summary(db)

    employees = employee_summary(db)

    orders = order_summary(db)

    fraud = fraud_summary(db)

    return {

        "ticket_decision":
            ticket_decision(tickets),

        "employee_decision":
            employee_decision(employees),

        "order_decision":
            order_decision(orders),

        "fraud_decision":
            fraud_decision(fraud)
    }