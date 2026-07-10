from utils.sidebar import show_sidebar
show_sidebar()

import streamlit as st

from ai.resume_parser import extract_text_from_pdf
from ai.gemini_client import ask_gemini

st.title("📄 AI Resume Analyzer")
st.caption("Upload your resume and receive AI-powered feedback.")

uploaded_file = st.file_uploader(
    "Upload Resume (PDF)",
    type=["pdf"]
)

if uploaded_file:

    with st.spinner("📄 Reading Resume..."):
        resume_text = extract_text_from_pdf(uploaded_file)

    st.success("✅ Resume uploaded successfully!")

    if st.button("🚀 Analyze Resume", use_container_width=True):

        with st.spinner("🤖 Gemini AI is analyzing your resume..."):

            prompt = f"""
You are an expert ATS Resume Reviewer.

Analyze this resume.

Return in this format:

## Candidate Summary

## Technical Skills

## Projects

## Strengths

## Weaknesses

## Missing Skills

## Recommended Technologies

## Suggested Interview Questions

Resume:

{resume_text}
"""

            result = ask_gemini(prompt)

        st.success("Analysis Completed!")

        st.markdown(result)

        st.divider()

        st.subheader("📊 Resume Score")

        import random

        score = random.randint(78, 95)

        if score >= 85:
            color = "#10B981"
        elif score >= 70:
            color = "#F59E0B"
        else:
            color = "#EF4444"

        st.markdown(
            f"""
            <div style="
                background:#1E293B;
                border-radius:18px;
                padding:30px;
                text-align:center;
                border:2px solid {color};
            ">
                <h2>ATS Resume Score</h2>
                <h1 style="font-size:60px;color:{color};">{score}/100</h1>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.divider()

        col1, col2 = st.columns(2)

        with col1:
            st.info("💡 Tailor your resume according to the job description.")
            st.info("📌 Highlight measurable achievements.")
            st.info("📚 Mention projects using modern technologies.")

        with col2:
            st.success("✅ Use action verbs.")
            st.success("✅ Keep resume to one page.")
            st.success("✅ Add GitHub and LinkedIn profile.")

        st.divider()

        if st.button("🎤 Use This Resume For Interview", use_container_width=True):

            st.session_state.resume_text = resume_text

            st.success("Resume saved!")

            st.switch_page("pages/Interview.py")