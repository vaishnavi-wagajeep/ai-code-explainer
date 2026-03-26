import streamlit as st


def render_sidebar():

    if "language" not in st.session_state:
        st.session_state.language = "python"

    st.sidebar.title("⚙️ Control Panel")

    model = st.sidebar.selectbox(
        "🧠 Model",
        ["llama3", "phi3","tinyllama"]
    )

    language = st.sidebar.selectbox(
        "💻 Language",
        ["python", "java", "cpp", "c", "javascript"],
        index=["python", "java", "cpp", "c", "javascript"].index(
            st.session_state.language
        )
    )

    st.session_state.language = language

    st.sidebar.success(f"{model} ready")

    return {
        "model": model,
        "language": language
    }