
"""
RetrieverAgent:
Given a traveler profile, propose candidate destinations / highlights.

In real systems, this is where you'd call:
- internal destination DB
- vector search (RAG)
- weather / cost APIs

Here we:
1. Keep a tiny built-in knowledge base (static dict)
2. Ask the LLM to select the best matches for the user's vibe
"""

from typing import Dict, Any, List
from .config import client, LLM_MODEL

# Example tiny knowledge base.
# In production, replace with real data / RAG.
CITY_DB = [
    {
        "city": "Tokyo",
        "tags": ["tech", "food", "shopping", "safe", "family"],
        "highlights": [
            "TeamLab Planets digital art",
            "Tsukiji Outer Market sushi tasting",
            "Day trip to Hakone hot springs"
        ],
    },
    {
        "city": "Bali",
        "tags": ["beach", "relax", "nature", "budget-flex", "family"],
        "highlights": [
            "Ubud rice terraces",
            "Nusa Penida snorkel trip",
            "Uluwatu sunset cliffs"
        ],
    },
    {
        "city": "Paris",
        "tags": ["romantic", "art", "walkable", "europe"],
        "highlights": [
            "Sunset at Montmartre",
            "Louvre highlights tour",
            "Seine river cruise"
        ],
    },
]


RETRIEVER_PROMPT = """
You are a Travel Research Agent.

Task:
1. You will receive a traveler profile and a small city database.
2. Pick 1-2 best-fit bases (cities / regions).
3. Briefly justify why those are a strong match.

Return STRICT JSON:
{
  "destinations": [
    {
      "city": "...",
      "why": "...",
      "must_do": ["...", "..."]
    }
  ]
}
"""


def retrieve_destinations(profile: Dict[str, Any]) -> Dict[str, Any]:
    """Ask the LLM to choose ideal destinations from CITY_DB based on profile."""
    payload = {
        "profile": profile,
        "city_db": CITY_DB,
    }
    resp = client.chat.completions.create(
        model=LLM_MODEL,
        messages=[
            {"role": "system", "content": RETRIEVER_PROMPT},
            {"role": "user", "content": str(payload)},
        ],
        temperature=0.4,
    )
    raw = resp.choices[0].message.content
    # We expect valid JSON. In production, add try/except.
    import json
    return json.loads(raw)
