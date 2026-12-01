
from crewai import Task


def create_startup_tasks(
    market_agent,
    validation_agent,
    risk_agent,
    financial_agent,
    growth_agent,
    report_agent
):

    market_task = Task(
        description=(
            "Analyze {startup_idea} in {industry}, "
            "country {country}, targeting {target_audience}. "
            "Identify customers, competitors and opportunities. "
            "Maximum 60 words."
        ),
        expected_output="Market research summary.",
        agent=market_agent,
        context=[]
    )

    validation_task = Task(
        description=(
            "Validate {startup_idea}. Evaluate customer demand, "
            "value proposition and feasibility. Maximum 60 words."
        ),
        expected_output="Startup validation summary.",
        agent=validation_agent,
        context=[]
    )

    risk_task = Task(
        description=(
            "Identify three major risks for {startup_idea} "
            "in {country}. Suggest a mitigation for each. "
            "Maximum 60 words."
        ),
        expected_output="Three risks and their solutions.",
        agent=risk_agent,
        context=[]
    )

    financial_task = Task(
        description=(
            "Prepare a budget plan for {startup_idea}. "
            "Available budget: {budget} {currency}. "
            "Suggest expense allocation and revenue models. "
            "Maximum 60 words."
        ),
        expected_output="Short financial plan.",
        agent=financial_agent,
        context=[]
    )

    growth_task = Task(
        description=(
            "Create a growth strategy for {startup_idea}. "
            "Target audience: {target_audience}. "
            "Suggest marketing channels and a three-month roadmap. "
            "Maximum 60 words."
        ),
        expected_output="Short growth strategy.",
        agent=growth_agent,
        context=[]
    )

    report_task = Task(
        description=(
            "Create a professional startup strategy report.\n\n"
            "Startup: {startup_idea}\n"
            "Country: {country}\n"
            "Industry: {industry}\n"
            "Budget: {budget} {currency}\n\n"
            "MARKET FINDINGS:\n{market_findings}\n\n"
            "VALIDATION FINDINGS:\n{validation_findings}\n\n"
            "RISK FINDINGS:\n{risk_findings}\n\n"
            "FINANCIAL FINDINGS:\n{financial_findings}\n\n"
            "GROWTH FINDINGS:\n{growth_findings}\n\n"
            "Write a report with these sections:\n"
            "1. Executive Summary\n"
            "2. Market Research\n"
            "3. Idea Validation\n"
            "4. SWOT Analysis\n"
            "5. Risk Assessment\n"
            "6. Financial Plan\n"
            "7. Business Model\n"
            "8. Marketing Strategy\n"
            "9. Growth Roadmap\n"
            "10. Final Recommendations\n\n"
            "Clearly identify assumptions. Do not invent statistics. "
            "Keep the report within 400 words."
        ),
        expected_output="A complete professional startup strategy report.",
        agent=report_agent,
        context=[]
    )

    return [
        market_task,
        validation_task,
        risk_task,
        financial_task,
        growth_task,
        report_task
    ]
