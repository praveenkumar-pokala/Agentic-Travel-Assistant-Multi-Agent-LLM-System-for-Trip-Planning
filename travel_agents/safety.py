
"""
SafetyAgent:
Review an itinerary and point out any red flags or stress points.

Example concerns:
- Too much travel in one day
- Activities too intense for kids / elders
- Potential timing issues (arriving somewhere after closing)
- Any generic safety alert

We do NOT claim real-time safety guarantees.
We just surface obvious stress points based on text reasoning.
"""

from typing import Dict[str, Any]
from .config import client, LLM_MODEL

SAFETY_PROMPT = """
You are a Safety / Practicality Agent.

You will receive an itinerary JSON.

Your job:
- Identify unrealistic pacing
- Flag "watch-outs" for kids/elderly
- Identify obviously risky / exhausting transitions

Return STRICT JSON:
{
  "concerns": [
    "short bullet style concern string",
    "..."
  ],
  "overall_risk_level": "low" | "medium" | "high"
}

If everything looks okay, concerns can be an empty list and risk_level can be "low".
Do NOT add travel advice that is unrelated to pacing/logistics/comfort.
"""


def review_safety(itinerary_plan: Dict[str, Any]) -> Dict[str, Any]:
    resp = client.chat.completions.create(
        model=LLM_MODEL,
        messages=[
            {"role": "system", "content": SAFETY_PROMPT},
            {"role": "user", "content": str(itinerary_plan)},
        ],
        temperature=0.2,
    )
    raw = resp.choices[0].message.content
    import json
    return json.loads(raw)
