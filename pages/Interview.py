import streamlit as st
import time
from components.interview_panel import interview_panel
from utils.sidebar import show_sidebar
from components.voice import voice_input
from components.interview_header import interview_header

# Uncomment after streamlit-webrtc is installed
# from components.interview_panel import interview_panel

from ai.resume_parser import extract_text_from_pdf
from ai.question_generator import generate_questions
from ai.evaluator import evaluate_interview

from database.db_manager import save_interview

show_sidebar()

st.title("🎤 AI Mock Interview")

# -----------------------------
# Session State
# -----------------------------

if "questions" not in st.session_state:
    st.session_state.questions = []

if "answers" not in st.session_state:
    st.session_state.answers = []

if "current_question" not in st.session_state:
    st.session_state.current_question = 0

if "result" not in st.session_state:
    st.session_state.result = None

if "start_time" not in st.session_state:
    st.session_state.start_time = None
# -----------------------------
# Header
# -----------------------------

total = max(len(st.session_state.questions), 1)

interview_header(
    interviewer="Strict FAANG Interviewer",
    current=st.session_state.current_question + 1,
    total=total,
    timer="Live"
)

# Webcam
interview_panel()

st.divider()

# Voice Recorder
voice_input()

st.divider()
# -----------------------------
# Resume Upload
# -----------------------------

if not st.session_state.questions:

    uploaded_file = st.file_uploader(
        "📄 Upload Resume",
        type=["pdf"]
    )


if uploaded_file:

    if st.button("🚀 Generate Interview", use_container_width=True):

        with st.spinner("Generating interview questions..."):

            resume_text = extract_text_from_pdf(uploaded_file)

            questions = generate_questions(resume_text)

            if not questions:
                st.error("Unable to generate interview questions.")
                st.stop()

            st.session_state.questions = questions
            st.session_state.answers = [""] * len(questions)
            st.session_state.current_question = 0
            st.session_state.start_time = time.time()

        st.rerun()

# -----------------------------
# Interview
# -----------------------------

if st.session_state.questions:

    idx = st.session_state.current_question

    question = st.session_state.questions[idx]

    st.markdown(f"""
    <div style="
        background:#1E293B;
        border-left:5px solid #3B82F6;
        border-radius:15px;
        padding:20px;
        margin-bottom:20px;
    ">
        <h4>🤖 AI Interviewer</h4>
        <p style="font-size:18px;">{question}</p>
    </div>
    """, unsafe_allow_html=True)

    answer = st.text_area(
        "Your Answer",
        value=st.session_state.answers[idx],
        height=220
    )

    st.session_state.answers[idx] = answer

    words = len(answer.split())

    c1, c2 = st.columns(2)

    with c1:
        st.caption(f"📝 Word Count : {words}")

    with c2:
        st.caption(f"⏱ Estimated Speaking : {max(1, words//130)} min")

    st.divider()

    b1, b2, b3, b4 = st.columns(4)

    with b1:
        if idx > 0:
            if st.button("⬅ Previous", use_container_width=True):
                st.session_state.current_question -= 1
                st.rerun()

    with b2:
        if idx < len(st.session_state.questions)-1:
            if st.button("⏭ Skip", use_container_width=True):
                st.session_state.current_question += 1
                st.rerun()

    with b3:
        if idx < len(st.session_state.questions)-1:
            if st.button("Next ➜", use_container_width=True):
                st.session_state.current_question += 1
                st.rerun()

    with b4:

        label = "✅ Submit" if idx == len(st.session_state.questions)-1 else "🛑 End"

        if st.button(label, use_container_width=True):

            with st.spinner("Evaluating Interview..."):

                result = evaluate_interview(
                    st.session_state.questions,
                    st.session_state.answers
                )

            if result is None:
                st.error("Interview evaluation failed.")
                st.stop()

            save_interview(result)

            st.session_state.result = result

            st.success("🎉 Interview Completed!")

            time.sleep(1)

            st.switch_page("pages/Dashboard.py")