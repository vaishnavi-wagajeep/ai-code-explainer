import streamlit as st


def render_sidebar():
    # ✅ Ensure language exists in session
    if "language" not in st.session_state:
        st.session_state.language = "python"

    # ---------------- MODEL ----------------
    model = st.selectbox(   # ✅ FIX: removed st.sidebar
        "🧠 Model",
        ["phi3", "tinyllama"],
        index=0
    )

    # ---------------- LANGUAGE ----------------
    languages = ["python", "java", "cpp", "c", "javascript"]

    try:
        current_index = languages.index(st.session_state.language)
    except ValueError:
        current_index = 0

    language = st.selectbox(   # ✅ FIX: removed st.sidebar
        "💻 Language",
        languages,
        index=current_index
    )

    # ✅ Save selection
    st.session_state.language = language

    st.markdown("---")
    st.success(f"✅ {model} ready")

    return {
        "model": model,
        "language": language
    }


# ---------------- SIDEBAR ----------------

settings = None
page = None

with st.sidebar:
    st.title("📂 Navigation")

    page = st.radio("", ["Editor", "History"])

    if st.button("Logout"):
        st.session_state.user = None
        st.rerun()

    # ✅ ONLY show controls in Editor
    if page == "Editor":
        st.markdown("## ⚙️ Control Panel")  # keep UI same feel
        settings = render_sidebar()
