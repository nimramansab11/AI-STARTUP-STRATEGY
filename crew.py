
import os
import time

from dotenv import load_dotenv
from crewai import Crew, LLM, Process

from agents.market_agent import create_market_agent
from agents.validation_agent import create_validation_agent
from agents.risk_agent import create_risk_agent
from agents.financial_agent import create_financial_agent
from agents.growth_agent import create_growth_agent
from agents.report_agent import create_report_agent

from tasks.startup_tasks import create_startup_tasks


load_dotenv()


def run_startup_advisor(inputs):

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError("GROQ_API_KEY is missing in .env file")

    model_name = os.getenv(
        "MODEL_NAME",
        "openai/gpt-oss-20b"
    )

    llm = LLM(
        model=f"groq/{model_name}",
        api_key=api_key,
        temperature=0.2,
        max_tokens=1000
    )

    # Create agents
    market_agent = create_market_agent(llm)
    validation_agent = create_validation_agent(llm)
    risk_agent = create_risk_agent(llm)
    financial_agent = create_financial_agent(llm)
    growth_agent = create_growth_agent(llm)
    report_agent = create_report_agent(llm)

    # Create tasks
    tasks = create_startup_tasks(
        market_agent,
        validation_agent,
        risk_agent,
        financial_agent,
        growth_agent,
        report_agent
    )

    first_five_tasks = tasks[:5]
    report_task = tasks[5]

    findings = []

    print("\nSTAGE 1: STARTING FIVE SPECIALIZED AGENTS")

    # Wait for any previous TPM usage to clear
    time.sleep(65)

    # Execute each agent separately
    for index, task in enumerate(first_five_tasks):

        print(f"\nRunning Agent {index + 1}/5: {task.agent.role}")

        single_crew = Crew(
            agents=[task.agent],
            tasks=[task],
            process=Process.sequential,
            verbose=False,
            memory=False
        )

        result = single_crew.kickoff(inputs=inputs)

        if result.tasks_output:
            output = result.tasks_output[0].raw
        else:
            output = str(result)

        findings.append(output)

        print(f"Completed: {task.agent.role}")

        # Wait between requests to reduce TPM usage
        if index < 4:
            print("Waiting 65 seconds for rate-limit window...")
            time.sleep(65)

    # Prepare short findings for report writer
    report_inputs = {
        **inputs,
        "market_findings": findings[0],
        "validation_findings": findings[1],
        "risk_findings": findings[2],
        "financial_findings": findings[3],
        "growth_findings": findings[4]
    }

    print("\nSTAGE 2: GENERATING FINAL REPORT")

    time.sleep(65)

    report_crew = Crew(
        agents=[report_agent],
        tasks=[report_task],
        process=Process.sequential,
        verbose=False,
        memory=False
    )

    final_result = report_crew.kickoff(inputs=report_inputs)

    return str(final_result)
