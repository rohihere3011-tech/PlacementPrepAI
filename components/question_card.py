import streamlit as st

def question_card(question):

    st.markdown("""
    <style>

    .question-card{
        background:#151F34;
        padding:28px;
        border-radius:18px;
        border:1px solid #26314F;
        color:white;
    }

    .question-label{
        color:#4F7DFD;
        font-size:13px;
        letter-spacing:2px;
        font-weight:bold;
    }

    .question{
        font-size:25px;
        line-height:1.8;
        font-weight:600;
        margin-top:15px;
    }

    </style>
    """, unsafe_allow_html=True)

    st.markdown(f"""
    <div class="question-card">

    <div class="question-label">
    QUESTION
    </div>

    <div class="question">
    {question}
    </div>

    </div>
    """, unsafe_allow_html=True)