
# Agentic Travel Assistant: Multi‑Agent LLM System for Trip Planning

## Overview

This repository implements a **multi‑agent Large Language Model (LLM) system** that builds end‑to‑end travel recommendations:
- Understand the traveler (preferences, constraints, vibe)
- Retrieve destination options
- Build a day-by-day itinerary
- Check safety / practicality / budget alignment
- Respond in natural language

It is designed for travel recommendation use‑cases where you want more than “here are top 10 places.”
Instead, you get a reasoning pipeline with specialized agents.

This repo is structured so teams can extend it for:
- Personalized city and activity recommendations
- Budget and time optimization
- Safety / visa / kid‑friendliness constraints
- Multi‑day itineraries


## Why Multi‑Agent?

Most “single LLM travel bots” do everything in one prompt. That fails in 3 places:
1. **Personalization memory**  
   The model forgets the user’s profile when the question gets long.

2. **Grounding**  
   The model will happily hallucinate that “there’s a night safari in Iceland in January.”  
   We want an explicit retrieval step + consistency checking.

3. **Safety / feasibility checks**  
   You don’t want to suggest “drive 9 hours overnight with kids” and “trek a glacier at 5 AM” in the same plan.

By splitting responsibilities into cooperating agents, we can:
- inspect each step,
- swap or fine-tune specific agents,
- or block unsafe plans before they reach the user.

You also get observability: you know *why* a final recommendation was produced.


## High-Level Flow

```text
User question
   ↓
ProfileAgent        → builds structured traveler profile
   ↓
RetrieverAgent      → proposes candidate destinations / highlights
   ↓
PlannerAgent        → converts profile + retrieved info into day-wise plan
   ↓
SafetyAgent         → flags issues, impossible hops, unsafe pacing
   ↓
SynthesizerAgent    → returns a warm final answer to the user
```

All of this orchestration is handled in `travel_agents/service.py`.


## Repo Structure

```text
agentic_travel_assistant_repo/
├─ README.md
├─ app.py                              # simple CLI-style demo
├─ notebooks/
│   └─ travel_multi_agent_demo.ipynb   # teaching / walkthrough notebook
└─ travel_agents/
   ├─ __init__.py
   ├─ config.py        # OpenAI client + model config
   ├─ memory.py        # lightweight in-memory user profile store
   ├─ retriever.py     # retrieves / ranks destinations (stub + LLM assist)
   ├─ planner.py       # builds itinerary using LLM
   ├─ safety.py        # checks pacing / safety / practicality using LLM
   ├─ synthesizer.py   # converts all agent outputs into final friendly text
   ├─ orchestrator.py  # wires the agents together step-by-step
   └─ service.py       # public entrypoint: answer_user_message()
```

### Key design choices
- **OpenAI client is centralized** in `config.py` so you can rotate models / keys in one place.
- **No direct LLM free-for-all DB/Internet calls**. Retrieval is explicit.
- **Child-safety / pacing checks** are made first-class, not an afterthought in the final answer.
- **Everything is auditable**:
  - ProfileAgent output
  - Retrieved city info
  - Planned itinerary
  - Safety review
  - Final synthesis


## Quickstart

### 1. Install dependencies
```bash
pip install openai nbformat
```

### 2. Set your API key
```bash
export OPENAI_API_KEY="sk-..."
```

### 3. Run the demo
```bash
python app.py
```

You should get a final travel recommendation response printed to console.

### 4. Explore the notebook
Open `notebooks/travel_multi_agent_demo.ipynb` in Jupyter / VSCode to:
- Inspect intermediate agent outputs
- Teach how multi‑agent orchestration works
- Pitch this design to leadership / investors / professors


## Production Notes

This repo intentionally keeps the core travel recommendation pipeline intact:
- Orchestrated multi-agent reasoning
- Travel itinerary construction
- Safety validation of results

But to productionize:
- Replace `retriever.py` stubs with your own city / activity DB or API.
- Add cost/time estimation per activity (distance, ticketing windows).
- Persist per-user profile in Redis / Postgres instead of in-memory.
- Add analytics and feedback loops so the system learns user taste over time.

This is how you move from a single-shot “travel chatbot” into an **agentic travel concierge**.
