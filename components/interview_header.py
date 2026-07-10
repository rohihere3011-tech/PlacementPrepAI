import streamlit as st


def interview_header(
    interviewer="Strict FAANG",
    current=1,
    total=5,
    timer="00:00",
):

    progress = current / max(total, 1)

    st.markdown("""
    <style>

    .interview-header{
        background:linear-gradient(135deg,#1E293B,#0F172A);
        border:1px solid #334155;
        border-radius:20px;
        padding:20px;
        margin-bottom:20px;
    }

    .header-title{
        font-size:28px;
        font-weight:700;
        color:white;
    }

    .header-sub{
        color:#94A3B8;
        font-size:15px;
    }

    .metric-title{
        color:#94A3B8;
        font-size:13px;
    }

    .metric-value{
        color:white;
        font-size:20px;
        font-weight:700;
    }

    </style>
    """, unsafe_allow_html=True)

    st.markdown('<div class="interview-header">', unsafe_allow_html=True)

    col1, col2, col3 = st.columns([3, 1, 1])

    with col1:
        st.markdown(
            f"""
            <div class="header-title">🤖 {interviewer}</div>
            <div class="header-sub">AI Mock Interview</div>
            """,
            unsafe_allow_html=True,
        )

    with col2:
        st.markdown(
            f"""
            <div class="metric-title">Time</div>
            <div class="metric-value">⏱ {timer}</div>
            """,
            unsafe_allow_html=True,
        )

    with col3:
        st.markdown(
            f"""
            <div class="metric-title">Progress</div>
            <div class="metric-value">{current}/{total}</div>
            """,
            unsafe_allow_html=True,
        )

    st.progress(progress)

    st.markdown("</div>", unsafe_allow_html=True)