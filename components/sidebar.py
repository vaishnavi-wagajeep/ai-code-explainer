import streamlit as st

def render_sidebar():

    st.sidebar.markdown("## ⚙️ Settings")

    mode = st.sidebar.selectbox("📊 Mode", ["Basic", "Deep Analysis"])

    feature = st.sidebar.selectbox(
        "🧩 Feature",
        ["Explain Code", "Find Bugs", "Optimize Code"]
    )

    model = st.sidebar.selectbox("🤖 Model", ["llama3", "phi3"])

    language = st.sidebar.selectbox(
        "💻 Language",
        ["python", "java", "c", "cpp", "javascript"]
    )

    st.sidebar.markdown("---")

    if st.sidebar.button("🗑️ Clear Chat"):
        st.session_state.clear()
        st.rerun()

    return {
        "mode": mode,
        "feature": feature,
        "model": model,
        "language": language
    }