from utils.sidebar import show_sidebar

show_sidebar()
import streamlit as st
import pandas as pd

from database.db_manager import get_all_interviews

st.set_page_config(page_title="Interview History", page_icon="📜")

st.title("📜 Interview History")

rows = get_all_interviews()

if len(rows) == 0:
    st.info("No interview history found.")
else:
    df = pd.DataFrame(
        rows,
        columns=[
            "ID",
            "Date",
            "Overall Score",
            "Technical",
            "Communication",
            "Problem Solving",
            "Confidence",
            "Strengths",
            "Weaknesses",
            "Suggestions",
        ],
    )

    st.dataframe(df, use_container_width=True)