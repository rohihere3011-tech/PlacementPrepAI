import streamlit as st


def recent_card(date, score):

    st.markdown(f"""
    <div class="card">

    <h4>📅 {date}</h4>

    <h2>{score}/100</h2>

    <p>Interview Score</p>

    </div>
    """, unsafe_allow_html=True)