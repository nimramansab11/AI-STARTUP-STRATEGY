
from crewai import Agent


def create_growth_agent(llm):
    return Agent(
        role="Startup Growth Strategist",

        goal=(
            "Create a practical marketing strategy, "
            "customer acquisition plan and growth roadmap."
        ),

        backstory=(
            "You are an expert in helping new startups "
            "attract customers and grow their businesses."
        ),

        llm=llm,
        verbose=False,
        allow_delegation=False,
        max_iter=1
    )
