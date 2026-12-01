
from crewai import Agent


def create_financial_agent(llm):
    return Agent(
        role="Startup Financial Analyst",

        goal=(
            "Create a realistic budget plan and suggest "
            "suitable revenue models."
        ),

        backstory=(
            "You are a startup financial analyst. "
            "You prepare simple and practical financial plans."
        ),

        llm=llm,
        verbose=False,
        allow_delegation=False,
        max_iter=1
    )
