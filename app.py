
"""
Simple CLI-like demo.
Run:
    export OPENAI_API_KEY="sk-..."
    python app.py
"""

from travel_agents.service import answer_user_message

if __name__ == "__main__":
    user_question = (
        "We are a couple traveling with one 6-year-old kid. "
        "5-day break in June, budget mid-level, we like beaches and nature. "
        "Please suggest a nice plan that's not too rushed."
    )

    prefs = {
        "budget_level": "mid",
        "travel_month": "June",
        "family_with_kids": True,
        "home_city": "Hyderabad",
        "trip_length_days": 5
    }

    final_answer = answer_user_message(user_question, prefs)
    print(final_answer)
