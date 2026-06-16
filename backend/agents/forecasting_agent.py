from services.forecasting_service import (
    ticket_forecast,
    employee_forecast,
    fraud_forecast
)

def forecasting_agent(question, db, domain=None):

    question = question.lower()

    if domain == "ticket":

        result = ticket_forecast(db)

        return f"""
📈 Ticket Forecast

Current Month Tickets: {result['current_month_tickets']}

Predicted Next Month: {result['predicted_next_month']}

Trend: {result['trend']}
"""

    elif domain == "employee":

        result = employee_forecast(db)

        return f"""
👨‍💼 Employee Forecast

Low Productivity Today:
{result['low_productivity_today']}

Predicted Next Month:
{result['predicted_next_month']}

Trend:
{result['trend']}
"""

    elif domain == "fraud":

        result = fraud_forecast(db)

        return f"""
🚨 Fraud Forecast

High Risk Transactions Today:
{result['high_risk_today']}

Predicted Next Month:
{result['predicted_next_month']}

Trend:
{result['trend']}
"""

    else:
        # "enterprise" / dashboard / unrecognized domain -> combine all forecasts
        ticket_result = ticket_forecast(db)
        employee_result = employee_forecast(db)
        fraud_result = fraud_forecast(db)

        return f"""
📈 Ticket Forecast
Current Month Tickets: {ticket_result['current_month_tickets']}
Predicted Next Month: {ticket_result['predicted_next_month']}
Trend: {ticket_result['trend']}

👨‍💼 Employee Forecast
Low Productivity Today: {employee_result['low_productivity_today']}
Predicted Next Month: {employee_result['predicted_next_month']}
Trend: {employee_result['trend']}

🚨 Fraud Forecast
High Risk Transactions Today: {fraud_result['high_risk_today']}
Predicted Next Month: {fraud_result['predicted_next_month']}
Trend: {fraud_result['trend']}
"""
    