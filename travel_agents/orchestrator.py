
"""
Orchestrator:
Runs the full multi-agent pipeline.

1. Build/merge traveler profile
2. Retrieve candidate destinations
3. Plan itinerary
4. Run safety review
5. Produce final friendly answer
"""

from typing import Dict[str, Any]

from .memory import update_user_profile, get_user_profile
from .retriever import retrieve_destinations
from .planner import plan_itinerary
from .safety import review_safety
from .synthesizer import synthesize_answer


def run_travel_assistant(user_message: str,
                         explicit_prefs: Dict[str, Any]) -> Dict[str, Any]:
    """
    user_message: free-form ask, like
      "Family trip in June for 5 days, around 2L INR budget, we like beaches and nature."
    explicit_prefs: dict like
      {
        "budget_level": "mid",
        "travel_month": "June",
        "family_with_kids": True,
        "home_city": "Hyderabad"
      }

    Returns:
        {
          "profile": ...,
          "destinations": ...,
          "itinerary": ...,
          "safety": ...,
          "final_answer": "... (string for user)"
        }
    """

    # 1. Merge user prefs into memory
    profile = update_user_profile({
        "raw_request": user_message,
        **explicit_prefs
    })

    # 2. Retrieve candidate destinations
    destinations = retrieve_destinations(profile)

    # 3. Plan itinerary
    itinerary_plan = plan_itinerary(profile, destinations)

    # 4. Safety review
    safety_review = review_safety(itinerary_plan)

    # 5. Final answer synthesis
    final_text = synthesize_answer(profile, itinerary_plan, safety_review)

    return {
        "profile": profile,
        "destinations": destinations,
        "itinerary": itinerary_plan,
        "safety": safety_review,
        "final_answer": final_text,
    }
