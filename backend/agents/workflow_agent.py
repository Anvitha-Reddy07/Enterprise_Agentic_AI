from services.workflow_service import run_workflows


def workflow_agent(db):

    result = run_workflows(db)

    summary = []

    if result["ticket_escalations"] > 0:

        summary.append(
            f"{result['ticket_escalations']} ticket escalations generated."
        )

    if result["employee_alerts"] > 0:

        summary.append(
            f"{result['employee_alerts']} employee alerts generated."
        )

    if result["fraud_alerts"] > 0:

        summary.append(
            f"{result['fraud_alerts']} fraud alerts generated."
        )

    return {

        "total_actions":
            result["total_actions"],

        "summary":
            summary,

        "actions":
            result["actions"]
    }