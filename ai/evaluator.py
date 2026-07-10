import json
import streamlit as st
from ai.gemini_client import ask_gemini


def evaluate_interview(questions, answers):

    interview = ""

    for q, a in zip(questions, answers):
        interview += f"""
Question:
{q}

Answer:
{a}

"""

    prompt = f"""
You are a Senior Software Engineer interviewer.

Evaluate this interview.

Return ONLY valid JSON.

Format:

{{
  "overall_score":90,
  "technical":88,
  "communication":82,
  "problem_solving":91,
  "confidence":80,
  "strengths":[
      "...",
      "..."
  ],
  "weaknesses":[
      "...",
      "..."
  ],
  "suggestions":[
      "...",
      "..."
  ]
}}

Interview:

{interview}
"""

    response = ask_gemini(prompt)

    # Gemini failed
    if response is None:
        return None

    try:
        response = (
            response.replace("```json", "")
                    .replace("```", "")
                    .strip()
        )

        return json.loads(response)

    except Exception:
        st.error("⚠️ Unable to evaluate the interview. Please try again.")
        return None