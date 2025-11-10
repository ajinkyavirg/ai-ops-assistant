from crewai.tools import tool

@tool
def search_kb(query: str) -> str:
    """A simple sample knowledge-base search."""
    kb = {
        "cpu": "High CPU usage often caused by infinite loops, memory leaks, or traffic spikes.",
        "database": "DB connection exhaustion may occur due to slow queries or connection leaks.",
        "s3": "S3 access denied commonly due to IAM misconfiguration.",
        "kubernetes": "CrashLoopBackOff often due to app crashes, config errors, or readiness probes.",
        "ssl": "Expiring certificates must be rotated before expiry to avoid outages."
    }
    query_lower = query.lower()
    for key, value in kb.items():
        if key in query_lower:
            return value
    return "No matching KB article found."
