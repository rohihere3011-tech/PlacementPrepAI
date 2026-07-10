import streamlit as st
from streamlit_mic_recorder import mic_recorder


def voice_input():

    st.subheader("🎤 Voice Answer")

    audio = mic_recorder(
        start_prompt="🎤 Start Recording",
        stop_prompt="⏹ Stop",
        use_container_width=True,
        key="voice_recorder"
    )

    if audio:
        st.success("✅ Voice Recorded")