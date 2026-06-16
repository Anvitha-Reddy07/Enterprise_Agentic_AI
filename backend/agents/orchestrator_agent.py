from langchain_groq import ChatGroq
from dotenv import load_dotenv
from agents.intent_router import route_intent
from agents.analytics_agent import analytics_agent
from agents.forecasting_agent import forecasting_agent
from agents.decision_agent import decision_agent
from agents.workflow_agent import workflow_agent
from agents.reporting_agent import reporting_agent

from services.analytics_service import (
    ticket_summary,
    employee_summary,
    order_summary,
    fraud_summary
)

from services.forecasting_service import (
    ticket_forecast,
    employee_forecast,
    fraud_forecast
)

from services.workflow_service import (
    run_workflows
)

from services.reporting_service import (
    generate_report
)

from services.decision_service import (
    ticket_decision,
    employee_decision,
    order_decision,
    fraud_decision
)

from rag.rag_agent import ask_rag

load_dotenv()

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0
)


def orchestrator_agent(question, db):

    q = question.lower()
    route = route_intent(question)

    query_types = route["query_types"]
    domain = route["domain"]

    print("Query Types:", query_types)
    print("Domain:", domain)

    # =====================================
    # KNOWLEDGE / GENERAL QUESTIONS -> RAG, no charts
    # =====================================
    if "knowledge" in query_types:

        rag_answer = ask_rag(question)

        return {
            "dashboard_mode": False,
            "query_types": ["knowledge"],
            "domain": domain,
            "executive_summary": rag_answer,
            "full_analysis": rag_answer,
            "workflow_data": None,
            "report_data": None,
            "kpis": {},
            "forecasts": {}
        }

    # =====================================
    # MULTI AGENT ORCHESTRATION
    # =====================================

    results = []
    workflow_data = None
    report_data = None

    dashboard_mode = "dashboard" in query_types

    if "analytics" in query_types and not dashboard_mode:

        print("Analytics Triggered")

        results.append(f"""
ANALYTICS AGENT

{analytics_agent(question, db, domain)}
""")

    if "forecast" in query_types and not dashboard_mode:

        print("Forecast Triggered")

        results.append(f"""
FORECASTING AGENT

{forecasting_agent(question, db, domain)}
""")

    if "recommendation" in query_types and not dashboard_mode:

        if domain == "ticket":

            decision = ticket_decision(ticket_summary(db))

            results.append(f"""
TICKET RECOMMENDATION

Root Cause:
{decision['root_cause']}

Recommendation:
{decision['recommendation']}
""")

        elif domain == "employee":

            decision = employee_decision(employee_summary(db))

            results.append(f"""
EMPLOYEE RECOMMENDATION

Root Cause:
{decision['root_cause']}

Recommendation:
{decision['recommendation']}
""")

        elif domain == "order":

            decision = order_decision(order_summary(db))

            results.append(f"""
ORDER RECOMMENDATION

Root Cause:
{decision['root_cause']}

Recommendation:
{decision['recommendation']}
""")

        elif domain == "fraud":

            decision = fraud_decision(fraud_summary(db))

            results.append(f"""
FRAUD RECOMMENDATION

Root Cause:
{decision['root_cause']}

Recommendation:
{decision['recommendation']}
""")

        else:
            # domain == "enterprise" or unrecognized -> all recommendations
            ticket_rec = ticket_decision(ticket_summary(db))
            employee_rec = employee_decision(employee_summary(db))
            order_rec = order_decision(order_summary(db))
            fraud_rec = fraud_decision(fraud_summary(db))

            results.append(f"""
ENTERPRISE RECOMMENDATIONS

Ticket:
Root Cause: {ticket_rec['root_cause']}
Recommendation: {ticket_rec['recommendation']}

Employee:
Root Cause: {employee_rec['root_cause']}
Recommendation: {employee_rec['recommendation']}

Order:
Root Cause: {order_rec['root_cause']}
Recommendation: {order_rec['recommendation']}

Fraud:
Root Cause: {fraud_rec['root_cause']}
Recommendation: {fraud_rec['recommendation']}
""")

    if "workflow" in query_types:

        print("Workflow Triggered")

        workflow_data = workflow_agent(db)
        results.append(str(workflow_data))

    if "report" in query_types:

        print("Reporting Triggered")

        report_data = generate_report(db)
        results.append(str(report_data))

    # =====================================
    # EXECUTIVE DASHBOARD MODE
    # =====================================
    if dashboard_mode:

        print("Executive Dashboard Triggered")

        # Force enterprise-wide (cross-domain) analytics + forecast
        results.append(
            analytics_agent(question, db, "enterprise")
        )

        results.append(
            forecasting_agent(question, db, "enterprise")
        )

        # Recommendations across all domains
        ticket_rec = ticket_decision(ticket_summary(db))
        employee_rec = employee_decision(employee_summary(db))
        order_rec = order_decision(order_summary(db))
        fraud_rec = fraud_decision(fraud_summary(db))

        results.append(f"""
EXECUTIVE RECOMMENDATIONS

Ticket:
{ticket_rec['recommendation']}

Employee:
{employee_rec['recommendation']}

Order:
{order_rec['recommendation']}

Fraud:
{fraud_rec['recommendation']}
""")

        # Dashboard also includes full workflow + report data
        if workflow_data is None:
            workflow_data = workflow_agent(db)
            results.append(str(workflow_data))

        if report_data is None:
            report_data = generate_report(db)
            results.append(str(report_data))

    # =====================================
    # FALLBACK -> RAG if nothing matched
    # =====================================
    if len(results) == 0 and not dashboard_mode:

        rag_answer = ask_rag(question)

        return {
            "dashboard_mode": False,
            "query_types": ["knowledge"],
            "domain": domain,
            "executive_summary": rag_answer,
            "full_analysis": rag_answer,
            "workflow_data": None,
            "report_data": None,
            "kpis": {},
            "forecasts": {}
        }

    print("RESULTS COUNT:", len(results))
    for r in results:
        print("==============")
        print(r)

    combined = "\n\n".join(results)

    prompt = f"""
You are an Enterprise AI Orchestrator.

User Question:
{question}

Query Types:
{query_types}

Domain:
{domain}

Agent Outputs:
{combined}

Rules:

1. Use ONLY the supplied agent outputs.
2. Do NOT invent information.
3. Do NOT reclassify the query.
4. Do NOT say:
   - "This query is closest to dashboard"
   - "Since query type is..."
   - "It seems like a dashboard query"

Section Rules:

If "analytics" is present in query_types:
Create:
## Analytics Summary

If "forecast" is present in query_types:
Create:
## Forecast Summary

If "recommendation" is present in query_types:
Create:
## Recommended Actions

If "workflow" is present in query_types:
Create:
## Workflow Actions

If "report" is present in query_types:
Create:
## Executive Report

If "dashboard" is present in query_types:
Create:
## Analytics Summary
## Forecast Summary
## Recommended Actions
## Workflow Actions
## Executive Report

Important:
- Include ONLY sections whose query type exists.
- For analytics, summarize findings and risks.
- For forecast, summarize predictions and trends.
- For recommendation, provide root cause and actions.
- Keep the response professional and concise.
"""

    response = llm.invoke(prompt)

    return {
        "dashboard_mode": dashboard_mode,
        "query_types": query_types,
        "domain": domain,
        "executive_summary": response.content[:500],
        "full_analysis": response.content,
        "workflow_data": workflow_data,
        "report_data": report_data,
        "kpis": {
            "tickets": ticket_summary(db),
            "employees": employee_summary(db),
            "orders": order_summary(db),
            "fraud": fraud_summary(db)
        },
        "forecasts": {
            "ticket": ticket_forecast(db),
            "employee": employee_forecast(db),
            "fraud": fraud_forecast(db)
        }
    }