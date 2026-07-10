import re
from ai.gemini_client import ask_gemini


def generate_questions(resume_text):

    prompt = f"""
You are a Senior FAANG interviewer.

Based on this resume generate exactly 5 interview questions.

Rules:
- Number every question.
- Only output the questions.
- No introduction.
- No explanation.

Resume:

{resume_text}
"""

    response = ask_gemini(prompt)

    if response is None:
        return []

    questions = re.findall(
        r"(?:^\d+[\).\s-]+)(.+)",
        response,
        re.MULTILINE,
    )

    return questions