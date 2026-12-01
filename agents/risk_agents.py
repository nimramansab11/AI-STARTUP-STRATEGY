
from crewai import Agent


def create_risk_agent(llm):
    return Agent(
        role="Startup Risk Analyst",

        goal=(
            "Identify major startup risks and suggest "
            "practical risk-reduction strategies."
        ),

        backstory=(
            "You are a business risk analyst specializing "
            "in financial, market, operational and legal risks."
        ),

        llm=llm,
        verbose=False,
        allow_delegation=False,
        max_iter=1
    )
