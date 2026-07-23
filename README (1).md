# Multi-Agent Basics — Writer & Editor Pipeline

A minimal two-agent system built with **LangChain** and the **Groq API**, where
one AI agent drafts content and a second AI agent reviews and improves it.

## How it works

```
Topic --> [Agent 1: Writer] --> raw draft --> [Agent 2: Editor] --> final output
```

- **Agent 1 — "DraftBot" (Writer)**
  Persona: fast, enthusiastic first-draft writer. Given a topic, it produces
  a 120–180 word paragraph. Temperature is set higher (0.7) so drafts feel
  natural and varied.

- **Agent 2 — "EditorGPT" (Editor/Critic)**
  Persona: meticulous editor with high standards. It receives the *topic +
  Agent 1's draft*, rewrites it for clarity/engagement, and explicitly lists
  what it changed and why. Temperature is set lower (0.2) for consistent,
  careful edits.

The two agents are connected using LangChain's LCEL (`prompt | model | parser`)
chains — Agent 1's output string is passed directly into Agent 2's prompt as
input, which is the "hand-off" step that makes this a multi-agent pipeline
rather than a single call.

## Setup

```bash
pip install -r requirements.txt
cp .env.example .env
# edit .env and paste your GROQ_API_KEY (free key from https://console.groq.com)
```

## Run

```bash
python multi_agent.py
```

This runs the pipeline on 2 topics (as required by the task) and:
1. Prints each agent's output live to the terminal (good for screen-recording).
2. Saves a full side-by-side report to `comparison_report.md`.

## What the Editor typically improves

Across runs, the Editor agent tends to:
- Replace vague/generic claims with more concrete phrasing
- Tighten repetitive or wordy sentences
- Improve the opening/closing sentence for engagement
- Fix awkward transitions between ideas

(Exact changes vary per run — see `comparison_report.md` after running, and
the `Changes Made:` section the Editor produces for each topic.)

## Files

- `multi_agent.py` — the two-agent pipeline
- `requirements.txt` — dependencies
- `.env.example` — template for your API key
- `comparison_report.md` — generated after running (draft vs. final output for both topics)
