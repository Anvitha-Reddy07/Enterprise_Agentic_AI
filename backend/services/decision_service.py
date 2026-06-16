# Ticket Decision Logic
def ticket_decision(ticket_data):

    open_tickets = ticket_data["open_tickets"]

    if open_tickets > 100:

        return {
            "root_cause":
            "High volume of unresolved tickets",

            "recommendation":
            "Increase support staffing and prioritize ticket resolution"
        }

    return {
        "root_cause":
        "Normal operations",

        "recommendation":
        "Continue monitoring"
    }


# Employee Decision Logic
def employee_decision(employee_data):

    low_productivity = employee_data[
        "low_productivity_employees"
    ]

    if low_productivity > 10:

        return {
            "root_cause":
            "Large number of low-performing employees",

            "recommendation":
            "Provide training and performance coaching"
        }

    return {
        "root_cause":
        "Productivity levels stable",

        "recommendation":
        "Maintain current workforce strategy"
    }


# Order Decision Logic
def order_decision(order_data):

    refund_orders = order_data[
        "refund_orders"
    ]

    if refund_orders > 20:

        return {
            "root_cause":
            "Refund volume is unusually high",

            "recommendation":
            "Investigate product quality and delivery issues"
        }

    return {
        "root_cause":
        "Refund levels normal",

        "recommendation":
        "Continue monitoring customer feedback"
    }


# Fraud Decision Logic
def fraud_decision(fraud_data):

    high_risk = fraud_data[
        "high_risk_transactions"
    ]

    if high_risk > 10:

        return {
            "root_cause":
            "Increase in suspicious transactions",

            "recommendation":
            "Initiate fraud investigation and notify risk team"
        }

    return {
        "root_cause":
        "Fraud risk under control",

        "recommendation":
        "Maintain current monitoring"
    }