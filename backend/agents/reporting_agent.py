from services.reporting_service import generate_report


def reporting_agent(db):

    report = generate_report(db)

    return report