
"""
Central config:
- Loads OpenAI API key
- Builds OpenAI client
- Centralizes model choice
"""

import os
from openai import OpenAI

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "YOUR_API_KEY_HERE")

client = OpenAI(api_key=OPENAI_API_KEY)

LLM_MODEL = "gpt-4o-mini"
