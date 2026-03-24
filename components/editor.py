import streamlit as st
from streamlit_ace import st_ace

def render_editor(language):

    # Initialize session state
    if "code" not in st.session_state:
        st.session_state.code = ""

    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown("### 💻 Write Your Code")

    code = st_ace(
        value=st.session_state.code,
        language=language,
        theme="monokai",
        height=300,
        auto_update=True,
        key="ace_editor"   # ✅ VERY IMPORTANT FIX
    )

    # Save input properly
    if code is not None:
        st.session_state.code = code

    st.markdown("</div>", unsafe_allow_html=True)

    return st.session_state.code