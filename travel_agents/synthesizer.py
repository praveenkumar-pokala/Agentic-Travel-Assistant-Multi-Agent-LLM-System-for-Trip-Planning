
"""
SynthesizerAgent:
Take profile + itinerary + safety review and produce final user-facing answer.

We keep the voice warm, confident, and clear. No JSON dump to end user.
"""

from typing import Dict[str, Any]
from .config import client, LLM_MODEL

SYNTH_PROMPT = """
You are the Final Travel Concierge.

You will receive:
1. profile (who is traveling, style, budget vibe)
2. itinerary (structured, day by day)
3. safety_review (concerns + risk level)

Your job:
Write a friendly, trust-building response for the traveler.

Rules:
- Start with a short summary of the trip vibe.
- Then present the day-by-day plan in readable bullet style
  (not raw JSON).
- If there are safety concerns, mention them gently at the end
  as "Practical Notes", not fear.
- Keep tone: calm, excited, respectful, human.
"""


def synthesize_answer(profile: Dict[str, Any],
                      itinerary_plan: Dict[str, Any],
                      safety_review: Dict[str, Any]) -> str:
    payload = {
        "profile": profile,
        "itinerary": itinerary_plan,
        "safety_review": safety_review,
    }
    resp = client.chat.completions.create(
        model=LLM_MODEL,
        messages=[
            {"role": "system", "content": SYNTH_PROMPT},
            {"role": "user", "content": str(payload)},
        ],
        temperature=0.5,
    )
    return resp.choices[0].message.content
