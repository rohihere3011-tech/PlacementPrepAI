import streamlit as st

# -------------------- PAGE CONFIG --------------------

st.set_page_config(
    page_title="PlacementPrep AI",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# -------------------- GLOBAL CSS --------------------

st.markdown("""
<style>

/* Hide Streamlit UI */

#MainMenu{
    visibility:hidden;
}

header{
    visibility:hidden;
}

footer{
    visibility:hidden;
}

/* Hide default sidebar */

[data-testid="stSidebar"]{
    display:none;
}

/* Full width */

.block-container{
    padding-top:0rem;
    padding-bottom:0rem;
    padding-left:0rem;
    padding-right:0rem;
    max-width:100%;
}

</style>
""", unsafe_allow_html=True)

# -------------------- CUSTOM CSS --------------------

from pathlib import Path

css_path = Path(__file__).parent / "assets" / "styles.css"

st.write("CSS exists:", css_path.exists())
st.write(css_path)

with open(css_path, encoding="utf-8") as f:
    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )

# -------------------- REDIRECT --------------------

st.switch_page("pages/Home.py")