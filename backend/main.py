from fastapi import FastAPI

from api.routes.tickets import router as ticket_router
from api.routes.employees import router as employee_router
from api.routes.orders import router as order_router
from api.routes.fraud import router as fraud_router
from authentication.auth_routes import router as auth_router

from api.routes.retrieval.ticket_retrieval import router as ticket_retrieval_router
from api.routes.retrieval.employee_retrieval import router as employee_retrieval_router
from api.routes.retrieval.order_retrieval import router as order_retrieval_router
from api.routes.retrieval.fraud_retrieval import router as fraud_retrieval_router

from api.routes.analytics.analytics import router as analytics_router
from api.routes.decision.decision import router as decision_router
from api.routes.forecasting.forecasting import router as forecast_router
from api.routes.reporting.reporting import router as reporting_router
from api.routes.workflow.workflow import router as workflow_router
from api.routes.copilot.copilot import router as copilot_router

app = FastAPI()

app.include_router(ticket_router)
app.include_router(employee_router)
app.include_router(order_router)
app.include_router(fraud_router)
app.include_router(auth_router)

app.include_router(ticket_retrieval_router)
app.include_router(employee_retrieval_router)
app.include_router(order_retrieval_router)
app.include_router(fraud_retrieval_router)
app.include_router(analytics_router)
app.include_router(decision_router)
app.include_router(forecast_router)
app.include_router(reporting_router)
app.include_router(workflow_router)
app.include_router(copilot_router)

@app.get("/")
def home():

    return {
        "message": "Enterprise AI Backend Running"
    }