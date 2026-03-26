from streamlit_ace import st_ace
import streamlit as st


def render_editor(language):

    st.subheader(f"📝 {language.upper()} Editor")

    code = st_ace(
        value=st.session_state.code,
        language=language,
        theme="monokai",
        height=400,
        key="ace_editor",
        auto_update=True
    )

    st.session_state.code = code if code else ""
    return st.session_state.code