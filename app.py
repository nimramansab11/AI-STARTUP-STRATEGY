
import os
from dotenv import load_dotenv
from crewai import Agent, Task, Crew, Process, LLM, Memory


# ==========================================
# 1. ENVIRONMENT AND LLM CONFIGURATION
# ==========================================

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError(
        "GROQ_API_KEY not found. Please check your .env file."
    )

model_name = os.getenv(
    "MODEL_NAME",
    "llama-3.3-70b-versatile"
)

llm = LLM(
    model=f"groq/{model_name}",
    api_key=api_key,
    temperature=0.3,
    max_completion_tokens=2048,
    reasoning_effort="low"
)
# ==========================================
# 2. MEMORY CONFIGURATION
# ==========================================

memory = Memory(
    llm=llm,
    embedder={
        "provider": "huggingface",
        "config": {
            "model_name": "sentence-transformers/all-MiniLM-L6-v2"
        }
    },
    storage="./student_memory"
)


# ==========================================
# 3. EXISTING STUDENT AGENTS
# ==========================================

analyst = Agent(
    role="Student Analyst",
    goal="Understand the student's profile and learning needs",
    backstory=(
        "You are an expert student analyst. "
        "Identify the student's name, skills, interests, "
        "weaknesses and learning preferences. "
        "Use previous memories whenever relevant. "
        "Never invent student information."
    ),
    llm=llm,
    verbose=True,
    allow_delegation=False
)

advisor = Agent(
    role="Learning Advisor",
    goal="Provide personalized learning recommendations",
    backstory=(
        "You are an experienced AI and programming instructor. "
        "You provide recommendations based on the student's "
        "skills, interests, previous lessons and stored memories."
    ),
    llm=llm,
    verbose=True,
    allow_delegation=False
)


# ==========================================
# 4. EXISTING STUDENT TASKS
# ==========================================

analysis_task = Task(
    description=(
        "Analyze the student's message: {message}. "
        "Extract relevant student information. "
        "Use previous memories to understand the student. "
        "Identify new information or updated preferences."
    ),
    expected_output=(
        "A factual student profile and an analysis "
        "of the current message."
    ),
    agent=analyst
)

advisor_task = Task(
    description=(
        "Respond to the student's message: {message}. "
        "Use the student analyst's findings and stored memories. "
        "Provide a personalized response. "
        "Do not ask for information that is already known."
    ),
    expected_output="A personalized and helpful response.",
    agent=advisor,
    context=[analysis_task]
)


# ==========================================
# 5. EXISTING MEMORY-ENABLED CREW
# ==========================================

student_crew = Crew(
    agents=[analyst, advisor],
    tasks=[analysis_task, advisor_task],
    process=Process.sequential,
    memory=memory,
    verbose=True
)


# ==========================================
# 6. STARTUP ADVISOR AGENTS
# ==========================================

market_agent = Agent(
    role="Market Research Analyst",
    goal="Analyze the startup market and identify opportunities",
    backstory=(
        "You are an experienced market research analyst. "
        "Study the target market, customer needs, competitors, "
        "market trends and potential opportunities. "
        "Clearly mention assumptions when live market data "
        "is not available."
    ),
    llm=llm,
    verbose=True,
    allow_delegation=False
)

validation_agent = Agent(
    role="Startup Idea Validation Expert",
    goal="Evaluate whether the startup idea solves a real problem",
    backstory=(
        "You are a startup validation expert. "
        "Evaluate customer problems, product-market fit, "
        "value proposition, demand and feasibility. "
        "Give practical validation suggestions."
    ),
    llm=llm,
    verbose=True,
    allow_delegation=False
)

risk_agent = Agent(
    role="Business Risk Analyst",
    goal="Identify startup risks and suggest mitigation strategies",
    backstory=(
        "You are a business risk analyst. "
        "Identify operational, financial, market, technical "
        "and competitive risks. Suggest realistic ways "
        "to reduce each risk."
    ),
    llm=llm,
    verbose=True,
    allow_delegation=False
)

financial_agent = Agent(
    role="Startup Financial Planner",
    goal="Prepare a basic startup financial plan",
    backstory=(
        "You are a startup financial planning expert. "
        "Analyze the available budget, possible expenses, "
        "revenue models and basic financial priorities. "
        "Do not invent exact market prices. Clearly label estimates."
    ),
    llm=llm,
    verbose=True,
    allow_delegation=False
)

growth_agent = Agent(
    role="Business Growth Strategist",
    goal="Create a practical startup growth strategy",
    backstory=(
        "You are a business growth strategist. "
        "Recommend customer acquisition strategies, marketing "
        "channels, branding ideas, partnerships and a realistic "
        "growth roadmap."
    ),
    llm=llm,
    verbose=True,
    allow_delegation=False
)

report_agent = Agent(
    role="Startup Strategy Report Writer",
    goal="Combine all findings into a professional startup report",
    backstory=(
        "You are a professional business report writer. "
        "Convert the previous agents' findings into a clear, "
        "structured and actionable startup strategy report. "
        "Include an executive summary, market analysis, validation, "
        "risks, financial plan, growth strategy and conclusion."
    ),
    llm=llm,
    verbose=True,
    allow_delegation=False
)


# ==========================================
# 7. STARTUP ADVISOR TASKS
# ==========================================

market_task = Task(
    description=(
        "Research the startup idea: {startup_idea}. "
        "Industry: {industry}. "
        "Country: {country}. "
        "Target audience: {target_audience}. "
        "Analyze the market, customer needs, competitors "
        "and possible opportunities."
    ),
    expected_output="A structured startup market research analysis.",
    agent=market_agent
)

validation_task = Task(
    description=(
        "Validate this startup idea: {startup_idea}. "
        "Use the market research findings. "
        "Evaluate the problem, customer demand, value proposition "
        "and product-market fit. Suggest ways to test the idea."
    ),
    expected_output="A startup idea validation report.",
    agent=validation_agent,
    context=[market_task]
)

risk_task = Task(
    description=(
        "Identify the major risks for this startup: {startup_idea}. "
        "Use the market research and validation findings. "
        "Cover market, financial, operational and technical risks. "
        "Provide mitigation strategies."
    ),
    expected_output="A risk assessment with mitigation strategies.",
    agent=risk_agent,
    context=[market_task, validation_task]
)

financial_task = Task(
    description=(
        "Create a basic financial plan for this startup: {startup_idea}. "
        "Available budget: {budget} {currency}. "
        "Use the financial and market context. "
        "Suggest budget allocation, expected expense categories "
        "and possible revenue models. Label all estimates clearly."
    ),
    expected_output="A practical startup financial plan.",
    agent=financial_agent,
    context=[market_task, validation_task, risk_task]
)

growth_task = Task(
    description=(
        "Create a growth strategy for: {startup_idea}. "
        "Industry: {industry}. "
        "Target audience: {target_audience}. "
        "Use all previous findings. "
        "Suggest marketing channels, customer acquisition "
        "and a step-by-step growth roadmap."
    ),
    expected_output="A practical startup growth strategy.",
    agent=growth_agent,
    context=[
        market_task,
        validation_task,
        risk_task,
        financial_task
    ]
)

report_task = Task(
    description=(
        "Prepare a complete professional startup strategy report "
        "for the following idea: {startup_idea}. "
        "Country: {country}. "
        "Industry: {industry}. "
        "Budget: {budget} {currency}. "
        "Combine the findings from all five previous agents. "
        "Use clear headings, practical recommendations, "
        "assumptions and a final action plan."
    ),
    expected_output=(
        "A complete startup strategy report with executive summary, "
        "market research, idea validation, risk analysis, "
        "financial planning, growth strategy and action plan."
    ),
    agent=report_agent,
    context=[
        market_task,
        validation_task,
        risk_task,
        financial_task,
        growth_task
    ]
)


# ==========================================
# 8. STARTUP ADVISOR CREW
# ==========================================

startup_crew = Crew(
    agents=[
        market_agent,
        validation_agent,
        risk_agent,
        financial_agent,
        growth_agent,
        report_agent
    ],
    tasks=[
        market_task,
        validation_task,
        risk_task,
        financial_task,
        growth_task,
        report_task
    ],
    process=Process.sequential,
    verbose=True
)


# ==========================================
# 9. STUDENT ASSISTANT FUNCTION
# ==========================================

def run_student_assistant():

    print("\nMemory-Enabled AI Learning Assistant")
    print("Type 'back' to return to the main menu.")
    print("Type 'memory' to inspect stored information.")
    print("Type 'recall' to search previous memories.")

    while True:

        message = input("\nStudent: ").strip()

        if message.lower() == "back":
            break

        elif message.lower() == "memory":
            print("\nStored Memory Structure:")
            print(memory.tree())
            continue

        elif message.lower() == "recall":

            query = input("Search memory: ").strip()

            if not query:
                continue

            matches = memory.recall(query, limit=5)

            for match in matches:
                print("\nMemory:", match.record.content)
                print("Relevance:", match.score)

            continue

        elif not message:
            continue

        try:
            result = student_crew.kickoff(
                inputs={"message": message}
            )

            print("\nAI Advisor:", result.raw)

        except Exception as error:
            print("\nStudent Assistant Error:", error)


# ==========================================
# 10. STARTUP ADVISOR FUNCTION
# ==========================================

def run_startup_advisor():

    print("\n========== AI STARTUP STRATEGY ADVISOR ==========")

    startup_idea = input("Enter your startup idea: ").strip()
    industry = input("Enter industry: ").strip()
    country = input("Enter country: ").strip()
    target_audience = input("Enter target audience: ").strip()
    budget = input("Enter your startup budget: ").strip()
    currency = input("Enter currency (e.g. PKR, USD): ").strip()

    if not all([
        startup_idea,
        industry,
        country,
        target_audience,
        budget,
        currency
    ]):
        print("\nPlease fill in all fields.")
        return

    startup_inputs = {
        "startup_idea": startup_idea,
        "industry": industry,
        "country": country,
        "target_audience": target_audience,
        "budget": budget,
        "currency": currency
    }

    print("\nYour startup strategy is being generated...")
    print("Six specialized agents are working. Please wait.\n")

    try:
        result = startup_crew.kickoff(
            inputs=startup_inputs
        )

        print("\n========== FINAL STARTUP STRATEGY REPORT ==========\n")
        print(result.raw)

        os.makedirs("reports", exist_ok=True)

        with open(
            "reports/startup_strategy_report.txt",
            "w",
            encoding="utf-8"
        ) as file:
            file.write(str(result.raw))

        print("\nReport saved successfully:")
        print("reports/startup_strategy_report.txt")

    except Exception as error:
        print("\nStartup Advisor Error:", error)


# ==========================================
# 11. MAIN MENU
# ==========================================

def main():

    while True:

        print("\n========================================")
        print("       AI MULTI-AGENT ASSISTANT")
        print("========================================")
        print("1. Student Learning Assistant")
        print("2. AI Startup Strategy Advisor")
        print("3. Exit")

        choice = input("\nChoose an option (1-3): ").strip()

        if choice == "1":
            run_student_assistant()

        elif choice == "2":
            run_startup_advisor()

        elif choice == "3":
            print("\nGoodbye!")
            break

        else:
            print("\nInvalid choice. Please select 1, 2 or 3.")


# ==========================================
# 12. RUN APPLICATION
# ==========================================

if __name__ == "__main__":
    main()
