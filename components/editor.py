import streamlit as st
from streamlit_ace import st_ace

def render_editor(language):

    if "code" not in st.session_state:
        st.session_state.code = ""

    st.markdown("### 💻 Write Your Code")

    code = st_ace(
        value=st.session_state.code,
        language=language,
        theme="monokai",
        height=300,
        auto_update=True,
        key=st.session_state.get("ace_key", "ace_editor")
    )

    if code is not None:
        st.session_state.code = code

    return st.session_state.code