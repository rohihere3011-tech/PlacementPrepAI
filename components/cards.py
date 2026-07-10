import streamlit as st


def metric_card(title, value, icon):

    st.markdown(
        f"""
        <div style="
            background:#151F34;
            padding:25px;
            border-radius:20px;
            border:1px solid rgba(255,255,255,.08);
            text-align:center;
            height:170px;
            box-shadow:0 12px 30px rgba(0,0,0,.3);
        ">

        <div style="font-size:40px;">
        {icon}
        </div>

        <h3 style="color:#9CA3AF;margin-bottom:5px;">
        {title}
        </h3>

        <h1 style="
        color:white;
        margin:0;
        font-size:42px;">
        {value}
        </h1>

        </div>
        """,
        unsafe_allow_html=True,
    )