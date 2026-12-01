
from crewai import Agent


def create_validation_agent(llm):
    return Agent(
        role="Startup Idea Validation Expert",

        goal=(
            "Evaluate customer demand, business feasibility "
            "and product-market fit."
        ),

        backstory=(
            "You are a startup consultant who evaluates "
            "business ideas and their market potential."
        ),

        llm=llm,
        verbose=False,
        allow_delegation=False,
        max_iter=1
    )
