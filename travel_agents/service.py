
"""
Public service entrypoint.

In a web app, your /travel-assistant endpoint would call answer_user_message()
with user text + any known preferences (budget, kids, time window, etc.).
"""

from typing import Dict[str, Any]
from .orchestrator import run_travel_assistant


def answer_user_message(user_message: str,
                         explicit_prefs: Dict[str, Any]) -> str:
    """
    Returns only the final user-facing answer string.
    For debugging / analytics you can directly call run_travel_assistant().
    """
    result = run_travel_assistant(user_message, explicit_prefs)
    return result["final_answer"]
