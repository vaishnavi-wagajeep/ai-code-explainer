import streamlit as st

from components.sidebar import render_sidebar
from components.editor import render_editor
from components.chat import render_chat

from utils.ai_handler import get_ai_response
from utils.formatter import format_output
from utils.executor import run_code


# ================== PAGE CONFIG ==================
st.set_page_config(page_title="AI Code Explainer", layout="wide")


# ================== MODERN UI CSS ==================
st.markdown("""
<style>

/* 🌙 Main App Background */
[data-testid="stAppViewContainer"] {
    background: linear-gradient(135deg, #0f172a, #020617);
    color: #e2e8f0;
}

/* 📌 Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #1e293b, #0f172a);
}

/* Sidebar text */
[data-testid="stSidebar"] * {
    color: #e2e8f0 !important;
}

/* 🔘 Inputs */
.stSelectbox div, .stSlider {
    background-color: #1e293b !important;
    color: white !important;
    border-radius: 8px;
}

/* 🧠 Bot Card */
.bot-card {
    background: rgba(30,41,59,0.95);
    padding: 20px;
    border-radius: 16px;
    margin: 15px 0;
    box-shadow: 0 8px 25px rgba(0,0,0,0.5);
}

/* 👨‍💻 User Message */
.user-msg {
    background: linear-gradient(135deg, #3b82f6, #2563eb);
    padding: 12px;
    border-radius: 12px;
    margin: 10px 0;
    text-align: right;
    color: white;
}

/* ✨ Buttons */
.stButton>button {
    background: linear-gradient(90deg, #3b82f6, #06b6d4);
    color: white;
    border-radius: 10px;
    padding: 10px;
    border: none;
    font-weight: 600;
}

/* 📦 Output box */
.output-box {
    background: #020617;
    border: 1px solid #334155;
    padding: 15px;
    border-radius: 10px;
    margin-top: 10px;
}

/* Spacing */
h3 {
    margin-top: 20px;
}

</style>
""", unsafe_allow_html=True)


# ================== TITLE ==================
st.markdown("""
<h1 style='text-align:center;
background: linear-gradient(90deg,#3b82f6,#06b6d4);
-webkit-background-clip:text;
color:transparent;'>
💬 AI Code Explainer
</h1>
""", unsafe_allow_html=True)


# ================== SESSION ==================
if "messages" not in st.session_state:
    st.session_state.messages = []

if "run_code_output" not in st.session_state:
    st.session_state.run_code_output = ""


# ================== SIDEBAR ==================
settings = render_sidebar()


# ================== EDITOR ==================
code = render_editor(settings["language"])


# ================== ACTION BUTTONS ==================
st.markdown("### ⚡ Actions")

col1, col2, col3 = st.columns([1, 1, 1])

with col1:
    explain_btn = st.button("🧠 Explain", use_container_width=True)

with col2:
    run_btn = st.button("⚡ Run Code", use_container_width=True)

with col3:
    clear_btn = st.button("🗑️ Clear", use_container_width=True)


# ================== BUTTON LOGIC ==================

# 🔥 CLEAR
if clear_btn:
    st.session_state.messages = []
    st.session_state.run_code_output = ""
    st.rerun()


# ⚡ RUN CODE
if run_btn and code.strip():
    if settings["language"] == "python":
        output = run_code(code)
        st.session_state.run_code_output = output
    else:
        st.session_state.run_code_output = "⚠️ Code execution only supported for Python"


# 🧠 EXPLAIN
if explain_btn and code.strip():

    if settings["feature"] == "Find Bugs":
        task = "Find bugs in this code"
    elif settings["feature"] == "Optimize Code":
        task = "Optimize this code"
    else:
        task = "Explain this code clearly"

    reply = get_ai_response(code, settings["model"], task)
    reply = format_output(reply)

    st.session_state.messages.append({
        "role": "user",
        "content": code
    })

    st.session_state.messages.append({
        "role": "assistant",
        "content": reply
    })


# ================== OUTPUT SECTION ==================

# ⚡ Show Run Output (styled)
if st.session_state.run_code_output:
    st.markdown("### ⚡ Code Output")
    st.markdown(f'<div class="output-box">{st.session_state.run_code_output}</div>', unsafe_allow_html=True)


# ================== CHAT ==================
render_chat(
    st.session_state.messages,
    code,
    settings["language"]
)