
from crewai import Agent


def create_report_agent(llm):
    return Agent(
        role="Startup Strategy Report Writer",

        goal=(
            "Combine research findings into a concise, "
            "professional startup strategy report."
        ),

        backstory=(
            "You are a business consultant who creates "
            "clear and practical reports for startup founders."
        ),

        llm=llm,
        verbose=False,
        allow_delegation=False,
        max_iter=1
    )
