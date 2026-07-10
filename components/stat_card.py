import streamlit as st

def stat_card(icon,title,value,color):

    st.markdown(f"""
    <div class='metric-card'>

    <h1>{icon}</h1>

    <h3>{value}</h3>

    <p>{title}</p>

    </div>
    """,unsafe_allow_html=True)