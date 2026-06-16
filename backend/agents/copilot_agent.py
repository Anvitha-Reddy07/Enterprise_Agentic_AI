from agents.orchestrator_agent import (
    orchestrator_agent
)


def enterprise_copilot(question, db):

    return orchestrator_agent(
        question,
        db
    )