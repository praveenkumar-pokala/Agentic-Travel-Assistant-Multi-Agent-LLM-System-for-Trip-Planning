
"""
PlannerAgent:
Take:
- user profile
- chosen destinations (with must-do items)

Produce:
- day-by-day itinerary

We keep it structured so:
- Safety agent can reason about pacing
- Synthesizer can turn it into beautiful natural language
"""

from typing import Dict, Any
from .config import client, LLM_MODEL

PLANNER_PROMPT = """
You are an Itinerary Planning Agent.

You will receive:
1. A traveler profile (budget, travel style, kids, etc.)
2. Candidate destinations with highlights.

Return STRICT JSON with:
{
  "itinerary": [
    {
      "day": 1,
      "base_city": "...",
      "morning": "...",
      "afternoon": "...",
      "evening": "...",
      "notes": "logistics hints, internal transfers etc."
    }
  ],
  "assumptions": "short bullet-style notes on budget and pace"
}

Rules:
- Be realistic with pacing. No 5-hour drives between breakfast and lunch.
- Kids => include breaks.
- Budget => avoid constant luxury spend.
- Mention internal transfers in notes (train, ferry, taxi).
"""


def plan_itinerary(profile: Dict[str, Any], destinations: Dict[str, Any]) -> Dict[str, Any]:
    payload = {
        "profile": profile,
        "destinations": destinations,
    }
    resp = client.chat.completions.create(
        model=LLM_MODEL,
        messages=[
            {"role": "system", "content": PLANNER_PROMPT},
            {"role": "user", "content": str(payload)},
        ],
        temperature=0.4,
    )
    raw = resp.choices[0].message.content
    import json
    return json.loads(raw)
