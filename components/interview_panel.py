import streamlit as st
from streamlit_webrtc import webrtc_streamer, WebRtcMode


def interview_panel():

    camera, status = st.columns([3,1], gap="large")

    with camera:

        st.markdown("### 🎥 Live Camera")

        webrtc_streamer(
            key="placementprep-camera",
            mode=WebRtcMode.SENDRECV,
            media_stream_constraints={
                "video": True,
                "audio": True,
            },
            async_processing=True,
        )

    with status:

        st.markdown("### 📊 Interview Status")

        st.success("🟢 Camera Connected")
        st.success("🎤 Microphone Connected")

        if st.session_state.questions:
            st.success("📄 Interview Ready")
        else:
            st.warning("📄 Upload Resume")

        total = max(len(st.session_state.questions), 1)

        st.metric(
            "Question",
            f"{st.session_state.current_question+1}/{total}"
        )