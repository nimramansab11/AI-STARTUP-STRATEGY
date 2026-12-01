
from crewai import Agent


def create_market_agent(llm):
    return Agent(
        role="Market Research Analyst",

        goal=(
            "Analyze target customers, competitors, "
            "market opportunities and industry trends."
        ),

        backstory=(
            "You are a market research expert who evaluates "
            "startup opportunities using realistic assumptions."
        ),

        llm=llm,
        verbose=False,
        allow_delegation=False,
        max_iter=1
    )
