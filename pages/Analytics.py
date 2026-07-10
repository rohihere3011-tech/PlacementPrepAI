from utils.sidebar import show_sidebar

show_sidebar()
import streamlit as st
import pandas as pd
import plotly.express as px

from database.db_manager import get_all_interviews

st.set_page_config(page_title="Analytics", page_icon="📈")

st.title("📈 Interview Analytics")

rows = get_all_interviews()

if len(rows) == 0:
    st.info("No interview data available.")
    st.stop()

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

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Interviews", len(df))

with col2:
    st.metric("Average Score", round(df["Overall Score"].mean(), 2))

with col3:
    st.metric("Highest Score", df["Overall Score"].max())

st.divider()

fig = px.line(
    df,
    x="Date",
    y="Overall Score",
    markers=True,
    title="Overall Score Progress"
)

st.plotly_chart(fig, use_container_width=True)

st.divider()

score_df = pd.DataFrame({
    "Category": [
        "Technical",
        "Communication",
        "Problem Solving",
        "Confidence"
    ],
    "Average Score": [
        df["Technical"].mean(),
        df["Communication"].mean(),
        df["Problem Solving"].mean(),
        df["Confidence"].mean(),
    ]
})

fig2 = px.bar(
    score_df,
    x="Category",
    y="Average Score",
    title="Average Category Scores"
)

st.plotly_chart(fig2, use_container_width=True)