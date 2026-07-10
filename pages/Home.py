import streamlit as st

from utils.sidebar import show_sidebar

from components.hero import hero
from components.stat_card import stat_card
from components.charts import progress_chart
from components.recent_card import recent_card
from components.tip_card import tip_card
from components.quick_actions import quick_actions

from database.db_manager import (
    get_dashboard_stats,
    get_recent_interviews,
    get_progress
)

show_sidebar()

stats = get_dashboard_stats()
recent = get_recent_interviews()
scores = get_progress()

# -------------------------------------------------
# Hero
# -------------------------------------------------

hero()

st.markdown("<br>", unsafe_allow_html=True)

# -------------------------------------------------
# KPI Cards
# -------------------------------------------------

c1, c2, c3 = st.columns(3)

with c1:
    stat_card(
        "🎤",
        "Total Interviews",
        str(stats["count"]),
        "#3B82F6"
    )

with c2:
    stat_card(
        "🏆",
        "Highest Score",
        f'{stats["best"]}%',
        "#10B981"
    )

with c3:
    stat_card(
        "📊",
        "Average Score",
        f'{stats["average"]}%',
        "#F59E0B"
    )

st.markdown("<br>", unsafe_allow_html=True)

# -------------------------------------------------
# Main Layout
# -------------------------------------------------

left, right = st.columns([2.3,1])

with left:

    st.markdown("## 📈 Performance Trend")

    if scores:

        st.plotly_chart(
            progress_chart(scores),
            use_container_width=True
        )

    else:

        st.info("No interview data available yet.")

with right:

    st.markdown("## 💡 AI Tip")

    tip_card()

st.markdown("<br>", unsafe_allow_html=True)

# -------------------------------------------------
# Quick Actions
# -------------------------------------------------

st.markdown("## ⚡ Quick Actions")

quick_actions()

st.markdown("<br>", unsafe_allow_html=True)

# -------------------------------------------------
# Recent Activity
# -------------------------------------------------

st.markdown("## 🕒 Recent Activity")

if recent:

    for date, score in recent:

        recent_card(date, score)

else:

    st.info("No interview sessions yet. Start your first interview!")

st.markdown("<br>", unsafe_allow_html=True)

# -------------------------------------------------
# Footer
# -------------------------------------------------

st.markdown(
    """
    <div style="
        text-align:center;
        color:#94A3B8;
        padding:30px 0;
        font-size:15px;
    ">
        🚀 PlacementPrep AI • Ace Your Next Interview
    </div>
    """,
    unsafe_allow_html=True
)