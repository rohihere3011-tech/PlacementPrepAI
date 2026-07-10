import streamlit as st
from utils.chart_utils import radar_chart, category_chart
from utils.sidebar import show_sidebar
from utils.pdf_utils import generate_pdf

show_sidebar()

st.title("📊 AI Interview Dashboard")
st.caption("Detailed AI Evaluation Report")

if "result" not in st.session_state or st.session_state.result is None:
    st.warning("Please complete an interview first.")
    st.stop()

data = st.session_state.result

score = data["overall_score"]

# -----------------------------
# Overall Score
# -----------------------------

if score >= 75:
    color = "#10B981"
elif score >= 55:
    color = "#F59E0B"
else:
    color = "#EF4444"

st.markdown(
    f"""
    <div style="
        background:#1E293B;
        border-radius:20px;
        padding:30px;
        text-align:center;
        border:2px solid {color};
        margin-bottom:25px;
    ">
        <h3>Overall Performance</h3>
        <h1 style="font-size:64px;color:{color};margin:0;">
            {score}/100
        </h1>
    </div>
    """,
    unsafe_allow_html=True,
)

# -----------------------------
# Category Scores
# -----------------------------

col1, col2 = st.columns(2)

with col1:

    st.subheader("💻 Technical Skills")
    st.progress(data["technical"] / 100)
    st.write(f"**{data['technical']}%**")

    st.subheader("🧠 Problem Solving")
    st.progress(data["problem_solving"] / 100)
    st.write(f"**{data['problem_solving']}%**")

with col2:

    st.subheader("🗣 Communication")
    st.progress(data["communication"] / 100)
    st.write(f"**{data['communication']}%**")

    st.subheader("😎 Confidence")
    st.progress(data["confidence"] / 100)
    st.write(f"**{data['confidence']}%**")

st.divider()

# -----------------------------
# Strengths
# -----------------------------

st.subheader("💪 Strengths")

cols = st.columns(2)

for i, item in enumerate(data["strengths"]):
    cols[i % 2].success(item)

# -----------------------------
# Weaknesses
# -----------------------------

st.subheader("⚠️ Weaknesses")

cols = st.columns(2)

for i, item in enumerate(data["weaknesses"]):
    cols[i % 2].warning(item)

# -----------------------------
# Suggestions
# -----------------------------

st.subheader("📚 AI Suggestions")

for item in data["suggestions"]:
    st.info(item)

st.divider()

# -----------------------------
# Performance Summary
# -----------------------------

st.subheader("📈 Performance Summary")

metric1, metric2, metric3, metric4 = st.columns(4)

metric1.metric("Technical", f"{data['technical']}%")
metric2.metric("Communication", f"{data['communication']}%")
metric3.metric("Confidence", f"{data['confidence']}%")
metric4.metric("Problem Solving", f"{data['problem_solving']}%")

st.divider()

...
# Suggestions
...

st.divider()

# Performance Summary
...

st.divider()

# <<< INSERT CHARTS HERE >>>

st.subheader("📊 AI Performance Analytics")

left, right = st.columns(2)

with left:
    st.plotly_chart(
        radar_chart(data),
        use_container_width=True,
    )

with right:
    st.plotly_chart(
        category_chart(data),
        use_container_width=True,
    )

st.divider()

# PDF Export
...

# -----------------------------
# Download PDF
# -----------------------------

st.subheader("📄 Export Report")

try:

    if st.button("Generate PDF Report", use_container_width=True):

        pdf_file = generate_pdf(data)

        with open(pdf_file, "rb") as f:

            st.download_button(
                "⬇ Download Interview Report",
                data=f,
                file_name="PlacementPrep_Report.pdf",
                mime="application/pdf",
                use_container_width=True,
            )

except Exception as e:

    st.error(f"PDF Generation Error: {e}")

st.divider()

# -----------------------------
# Restart
# -----------------------------

if st.button("🎤 Start New Interview", use_container_width=True):

    for key in [
        "questions",
        "answers",
        "current_question",
        "result",
        "start_time",
    ]:
        if key in st.session_state:
            del st.session_state[key]

    st.switch_page("pages/Interview.py")