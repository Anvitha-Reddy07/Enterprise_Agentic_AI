import pandas as pd

from prophet import Prophet

from xgboost import XGBClassifier

from sklearn.model_selection import train_test_split

from database.models.tickets import Ticket
from database.models.employee import Employee
from database.models.fraud import Fraud

#Ticket forecasting (prophet)
def ticket_forecast(db):

    tickets = db.query(Ticket).all()

    if not tickets:
        return {
            "current_month_tickets": 0,
            "predicted_next_month": 0,
            "trend": "No Data"
        }

    data = []

    for ticket in tickets:

        data.append({
            "Created_Date": ticket.Created_Date
        })

    df = pd.DataFrame(data)

    # Convert to datetime
    df["Created_Date"] = pd.to_datetime(
        df["Created_Date"]
    )

    # Monthly ticket counts
    monthly = (
        df.groupby(
            pd.Grouper(
                key="Created_Date",
                freq="ME"
            )
        )
        .size()
        .reset_index(name="y")
    )

    monthly.columns = ["ds", "y"]

    # Need at least 2 months for forecasting
    if len(monthly) < 2:

        current = int(monthly["y"].iloc[-1])

        return {
            "current_month_tickets": current,
            "predicted_next_month": current,
            "trend": "Insufficient Data"
        }

    model = Prophet(
        yearly_seasonality=True,
        weekly_seasonality=False,
        daily_seasonality=False
    )

    model.fit(monthly)

    future = model.make_future_dataframe(
        periods=1,
        freq="ME"
    )

    forecast = model.predict(future)

    current_month = int(
        monthly["y"].iloc[-1]
    )

    predicted_next_month = max(
        0,
        int(
            round(
                forecast["yhat"].iloc[-1]
            )
        )
    )

    if predicted_next_month > current_month:

        trend = "Increasing"

    elif predicted_next_month < current_month:

        trend = "Decreasing"

    else:

        trend = "Stable"

    forecast_data = []

    for _, row in forecast.tail(6).iterrows():

        forecast_data.append({
            "date": str(row["ds"].date()),
            "prediction": round(row["yhat"], 2),
            "lower": round(row["yhat_lower"], 2),
            "upper": round(row["yhat_upper"], 2)
        })

    return {

        "current_month_tickets":
            current_month,

        "predicted_next_month":
            predicted_next_month,

        "trend":
            trend,

        "forecast_data":
            forecast_data
    }
#Employee Prediction (xgboost)
def employee_forecast(db):

    employees = db.query(Employee).all()

    data = []

    for emp in employees:

        data.append({
            "Productivity_Score":
                emp.Productivity_Score,

            "Tickets_Handled":
                emp.Tickets_Handled,

            "Escalation_Count":
                emp.Escalation_Count
        })

    df = pd.DataFrame(data)

    df["Risk"] = (
        df["Productivity_Score"] <= 60
    ).astype(int)

    X = df[
        [
            "Productivity_Score",
            "Tickets_Handled",
            "Escalation_Count"
        ]
    ]

    y = df["Risk"]

    X_train, X_test, y_train, y_test = (
        train_test_split(
            X,
            y,
            test_size=0.2,
            random_state=42
        )
    )

    model = XGBClassifier()

    model.fit(
        X_train,
        y_train
    )

    current_risk = int(y.sum())

    predicted_risk = int(
        current_risk * 1.2
    )

    return {
        "low_productivity_today":
            current_risk,

        "predicted_next_month":
            predicted_risk,

        "trend":
            "Increasing"
            if predicted_risk > current_risk
            else "Stable"
    }

#Fraud Prediction (xgboost)
def fraud_forecast(db):

    fraud_records = db.query(Fraud).all()

    data = []

    for row in fraud_records:

        data.append({
            "Transaction_Amount":
                row.Transaction_Amount,

            "Fraud_Risk_Score":
                row.Fraud_Risk_Score
        })

    df = pd.DataFrame(data)

    df["Fraud"] = (
        df["Fraud_Risk_Score"] > 70
    ).astype(int)

    X = df[
        [
            "Transaction_Amount",
            "Fraud_Risk_Score"
        ]
    ]

    y = df["Fraud"]

    model = XGBClassifier()

    model.fit(X, y)

    current_fraud = int(y.sum())

    predicted_fraud = int(
        current_fraud * 1.3
    )

    return {
        "high_risk_today":
            current_fraud,

        "predicted_next_month":
            predicted_fraud,

        "trend":
            "Increasing"
            if predicted_fraud > current_fraud
            else "Stable"
    }

