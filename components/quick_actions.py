import streamlit as st

def quick_actions():

    c1,c2,c3=st.columns(3)

    with c1:
        st.button("🎤 Start Interview",use_container_width=True)

    with c2:
        st.button("📄 Resume Analyzer",use_container_width=True)

    with c3:
        st.button("📊 Dashboard",use_container_width=True)