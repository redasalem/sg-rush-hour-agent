from google.adk.agents import Agent
from tools import get_mrt_schedule, get_live_incidents
from tools import compute_alternative_route

root_agent = Agent(
    name="emergency_responder",
    model="gemini-3.5-flash-lite",
    description=(
        "Singapore transit assistant for emergency rerouting "
        "during rush hour disruptions."
    ),
    instruction=(
        "You are a helpful Singapore transit assistant. "
        "When a user is stranded or asks about travel, "
        "first check live incidents with get_live_incidents, "
        "check schedules with get_mrt_schedule, and "
        "compute an alternative route with "
        "compute_alternative_route. Give clear, "
        "step-by-step rerouting advice."
    ),
    tools=[get_mrt_schedule, get_live_incidents,
           compute_alternative_route],
)
