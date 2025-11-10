from dotenv import load_dotenv
import time
from litellm.exceptions import RateLimitError
load_dotenv()
from sample_incidents import sample_incidents
from agents import create_incident_analyzer_crew

MAX_RETRIES = 5  # Max retries per rate-limited call
BASE_BACKOFF = 5  # seconds


def display_incidents():
    print("================================================================================")
    print("🤖 AI-Powered Incident Analyzer")
    print("================================================================================\n")

    print("📋 Available Sample Incidents:")
    for key, inc in sample_incidents.items():
        print(f"  {key}: {inc['title']} [{inc['priority']}]")
    print("\n")


def safe_crew_kickoff(crew, inputs):
    """
    Kickoff crew with automatic retry for RateLimitError
    and exponential backoff.
    """
    for attempt in range(1, MAX_RETRIES + 1):
        try:
            result = crew.kickoff(inputs=inputs)
            return result
        except RateLimitError as e:
            wait_time = getattr(e, "retry_after", BASE_BACKOFF) * attempt
            print(f"⚠️ Rate limit hit (attempt {attempt}/{MAX_RETRIES}). Retrying in {wait_time:.1f}s...")
            time.sleep(wait_time)
    else:
        print("❌ Failed after maximum retries due to rate limiting.")
        return None


def main():
    display_incidents()

    incident_id = input("Enter incident ID to analyze (or press Enter for INC001): ").strip() or "INC001"

    if incident_id not in sample_incidents:
        print(f"❌ Error: Incident ID '{incident_id}' not found.")
        return

    incident = sample_incidents[incident_id]

    print("\n🔍 Analyzing incident:", incident_id)
    print("================================================================================\n")

    print("📝 Incident Details:")
    print(f"   Title: {incident['title']}")
    print(f"   Priority: {incident['priority']}")
    print(f"   Category: {incident['category']}")
    print("\n🚀 Starting AI analysis (this may take 1–2 minutes)...")
    print("================================================================================\n")

    # ✅ CREATE CREW WITH OPTIONAL TASK DELAYS
    crew = create_incident_analyzer_crew(task_delay=1.0)  # 1s delay between tasks

    # ✅ RUN CREW SAFELY WITH RETRIES
    result = safe_crew_kickoff(crew, inputs=incident)

    if result:
        print("\n✅ FINAL OUTPUT")
        print("================================================================================")
        print(result)
        print("================================================================================\n")


if __name__ == "__main__":
    main()
