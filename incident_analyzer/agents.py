import os
from dotenv import load_dotenv
load_dotenv()
from crewai import Agent, Task, Crew, Process, LLM
from tools import search_kb

# ✅ Configure Groq LLM properly with max_tokens cap
groq_llm = LLM(
    model="groq/llama-3.3-70b-versatile",
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1",
    max_tokens=500  # Limit token usage per call
)


def create_incident_analyzer_crew(task_delay: float = 1.0):
    """
    Create Crew with 3 agents for incident analysis,
    optional delay (in seconds) between tasks to prevent hitting rate limits.
    """

    # ✅ INCIDENT ANALYZER AGENT
    incident_analyzer = Agent(
        role="Incident Analyzer",
        goal="Analyze incident details and identify key symptoms and impacted systems.",
        backstory=(
            "You are a veteran Site Reliability Engineer skilled in analyzing "
            "incident descriptions and identifying affected components, patterns, "
            "and high-risk signals."
        ),
        llm=groq_llm,
        allow_delegation=False,
        verbose=True
    )

    # ✅ ROOT CAUSE INVESTIGATOR AGENT
    root_cause_investigator = Agent(
        role="Root Cause Investigator",
        goal="Determine the likely root cause based on symptoms and available data.",
        backstory=(
            "You are an expert DevOps engineer who specializes in log analysis, "
            "infra debugging, and dependency insights."
        ),
        llm=groq_llm,
        tools=[search_kb],
        allow_delegation=False,
        verbose=True
    )

    # ✅ RESOLUTION PLANNER AGENT
    resolution_planner = Agent(
        role="Resolution Planner",
        goal="Create a safe and actionable step-by-step resolution plan.",
        backstory=(
            "You write clean, safe, rollback-ready incident resolution guides. "
            "Your plans prioritize minimal downtime and clarity."
        ),
        llm=groq_llm,
        tools=[search_kb],
        allow_delegation=False,
        verbose=True
    )

    # ✅ TASKS
    analyze_task = Task(
        description="Analyze the incident and extract symptoms, affected systems, and risk level.",
        agent=incident_analyzer,
        expected_output="Clear structured analysis of incident symptoms and impact.",
        delay_after=task_delay  # Delay after this task
    )

    root_cause_task = Task(
        description="Investigate potential root causes based on the analyzer's findings.",
        agent=root_cause_investigator,
        expected_output="Likely root causes with justification.",
        delay_after=task_delay
    )

    resolution_task = Task(
        description="Prepare a resolution plan that is actionable and safe.",
        agent=resolution_planner,
        expected_output="Step-by-step resolution instructions.",
        delay_after=task_delay
    )

    # ✅ CREW WITH ALL 3 AGENTS
    crew = Crew(
        agents=[incident_analyzer, root_cause_investigator, resolution_planner],
        tasks=[analyze_task, root_cause_task, resolution_task],
        process=Process.sequential,
        verbose=True
    )

    return crew
