import streamlit as st


def show_sidebar():
    with st.sidebar:

        st.markdown(
            """
            <h1 style='text-align:center;
            color:white;
            font-size:30px;'>
            🚀 PlacementPrep AI
            </h1>
            """,
            unsafe_allow_html=True,
        )

        st.markdown(
            "<p style='text-align:center;color:#9CA3AF;'>Ace Your Next Interview</p>",
            unsafe_allow_html=True,
        )

        st.divider()

        st.page_link("app.py", label="🏠 Home")
        st.page_link("pages/Resume_Analyzer.py", label="📄 Resume Analyzer")
        st.page_link("pages/Interview.py", label="🎤 Live Interview")
        st.page_link("pages/Dashboard.py", label="📊 Dashboard")
        st.page_link("pages/Analytics.py", label="📈 Analytics")
        st.page_link("pages/History.py", label="🕒 History")

        st.divider()

        st.markdown("### 📈 Your Progress")

        st.progress(75)

        col1, col2 = st.columns(2)

        with col1:
            st.metric("Interviews", "12")

        with col2:
            st.metric("Best", "92%")

        st.divider()

        st.success("🟢 Ready")

