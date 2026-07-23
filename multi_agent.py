"""
Multi-Agent Basics: Two AIs Working Together
----------------------------------------------
Agent 1 (Writer)  -> drafts content on a given topic
Agent 2 (Editor)  -> reviews Agent 1's draft, improves it, and explains
                     exactly what was changed and why

Built with LangChain (ChatPromptTemplate + Runnable chains) and the
Groq API (fast, free-tier LLM inference).
"""

import os
from datetime import datetime
from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# ---------------------------------------------------------------------------
# Setup
# ---------------------------------------------------------------------------
load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
if not GROQ_API_KEY:
    raise RuntimeError(
        "GROQ_API_KEY not found. Copy .env.example to .env and add your key."
    )

MODEL_NAME = "llama-3.3-70b-versatile"

# ---------------------------------------------------------------------------
# Agent 1: The Writer
# ---------------------------------------------------------------------------
# Higher temperature -> more creative / natural first drafts.
writer_llm = ChatGroq(model=MODEL_NAME, temperature=0.7, api_key=GROQ_API_KEY)

writer_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are 'DraftBot', a fast, enthusiastic content writer. "
            "Your job is ONLY to produce a first draft — you are not a perfectionist. "
            "Given a topic, write a clear, informative paragraph (120-180 words) "
            "for a general audience. Do not add headings, bullet points, or "
            "commentary. Just return the paragraph.",
        ),
        ("human", "Topic: {topic}"),
    ]
)

# LangChain Expression Language (LCEL): pipe the prompt into the model,
# then parse the model's message object into a plain string.
writer_chain = writer_prompt | writer_llm | StrOutputParser()

# ---------------------------------------------------------------------------
# Agent 2: The Editor / Critic
# ---------------------------------------------------------------------------
# Lower temperature -> more consistent, careful, analytical edits.
editor_llm = ChatGroq(model=MODEL_NAME, temperature=0.2, api_key=GROQ_API_KEY)

editor_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are 'EditorGPT', a meticulous editor and critic with high "
            "standards for clarity, accuracy, and engagement. You receive a "
            "topic and a first draft written by another writer. Your job:\n"
            "1. Rewrite the draft so it is clearer, tighter, and more engaging "
            "   (fix weak wording, vague claims, repetition, and awkward phrasing).\n"
            "2. Keep it roughly the same length as the original draft.\n"
            "3. After the rewritten version, add a section titled "
            "'Changes Made:' with 3-5 short bullet points explaining exactly "
            "what you improved and why (e.g. 'Replaced vague claim X with a "
            "concrete example', 'Shortened sentence Y for readability').\n"
            "Format your response as:\n\n"
            "Improved Draft:\n<rewritten paragraph>\n\nChanges Made:\n- ...\n- ...",
        ),
        ("human", "Topic: {topic}\n\nOriginal Draft:\n{draft}"),
    ]
)

editor_chain = editor_prompt | editor_llm | StrOutputParser()


# ---------------------------------------------------------------------------
# Pipeline: run both agents on one topic
# ---------------------------------------------------------------------------
def run_pipeline(topic: str) -> dict:
    print(f"\n{'='*70}\nTOPIC: {topic}\n{'='*70}")

    print("\n[Agent 1 - Writer] Drafting...")
    draft = writer_chain.invoke({"topic": topic})
    print(draft)

    print("\n[Agent 2 - Editor] Reviewing and improving...")
    edited = editor_chain.invoke({"topic": topic, "draft": draft})
    print(edited)

    return {"topic": topic, "draft": draft, "edited": edited}


def save_report(results: list, path: str = "comparison_report.md") -> None:
    """Save a side-by-side markdown report of all runs for the demo video."""
    lines = [f"# Multi-Agent Pipeline Report\n\nGenerated: {datetime.now()}\n"]
    for i, r in enumerate(results, 1):
        lines.append(f"\n## Run {i}: {r['topic']}\n")
        lines.append("### Agent 1 (Writer) — Raw Draft\n")
        lines.append(r["draft"] + "\n")
        lines.append("### Agent 2 (Editor) — Final Output\n")
        lines.append(r["edited"] + "\n")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"\nSaved comparison report to {path}")


# ---------------------------------------------------------------------------
# Run on 2 different topics (task requirement)
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    topics = [
        "Why remote work is reshaping how companies hire talent",
        "How electric vehicles are changing the used-car market",
    ]

    all_results = [run_pipeline(t) for t in topics]
    save_report(all_results)
