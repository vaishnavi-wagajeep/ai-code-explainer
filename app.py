import streamlit as st

from components.sidebar import render_sidebar
from components.editor import render_editor
from components.chat import render_chat

from utils.formatter import format_output
from utils.executor import run_code
from utils.ai_handler import get_ai_response_stream
import json
import os


# ================== PAGE CONFIG ==================
st.set_page_config(page_title="AI Code Explainer", layout="wide")


# ================== CSS ==================
st.markdown("""
<style>

/* Background */
[data-testid="stAppViewContainer"] {
    background: linear-gradient(135deg, #0f172a, #020617);
    color: #e2e8f0;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #1e293b, #0f172a);
}

/* Sidebar text */
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] p {
    color: #ffffff !important;
}

/* Selectbox */
div[data-baseweb="select"] {
    background-color: #0f172a !important;
    border: 1px solid #334155 !important;
    border-radius: 10px !important;
}

div[data-baseweb="select"] span {
    color: #ffffff !important;
}

/* Buttons */
.stButton>button {
    background: linear-gradient(90deg, #3b82f6, #06b6d4);
    color: white;
    border-radius: 10px;
    padding: 10px;
    border: none;
    font-weight: 600;
}

/* Chat bubbles */
.bot-msg {
    background: rgba(30,41,59,0.95);
    padding: 20px;
    border-radius: 16px;
    margin: 15px 0;
}

.user-msg {
    background: linear-gradient(135deg, #3b82f6, #2563eb);
    padding: 12px;
    border-radius: 12px;
    text-align: right;
    color: white;
}

/* Output */
.output-box {
    background: #020617;
    border: 1px solid #334155;
    padding: 15px;
    border-radius: 10px;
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

if "output" not in st.session_state:
    st.session_state.output = ""

if "code" not in st.session_state:
    st.session_state.code = ""


# ================== SIDEBAR ==================
settings = render_sidebar()


# ================== EDITOR ==================
code = render_editor(settings["language"])


# ================== ACTION BUTTONS ==================
st.markdown("### ⚡ Actions")

col1, col2, col3 = st.columns(3)

with col1:
    explain_btn = st.button("🧠 Explain", use_container_width=True)

with col2:
    run_btn = st.button("⚡ Run Code", use_container_width=True)

with col3:
    clear_btn = st.button("🗑️ Clear", use_container_width=True)


# ================== CLEAR ==================

if clear_btn:
    # Clear all session state variables
    st.session_state.messages = []
    st.session_state.output = ""
    st.session_state.code = ""
    
    # Reset Ace editor key to force full refresh
    st.session_state.ace_key = str(len(st.session_state))
    
    # Set a flag to hide output temporarily
    st.session_state.show_output = False
    
    # Force Streamlit to rerun
    st.rerun()




# ================== RUN CODE ==================
if run_btn and code.strip():
    if settings["language"] == "python":
        st.session_state.output = run_code(code)
    else:
        st.session_state.output = "⚠️ Only Python execution supported"


# ================== EXPLAIN (STREAMING FIXED) ==================
if explain_btn and code.strip():

    if settings["feature"] == "Find Bugs":
        task = "Find bugs in this code"
    elif settings["feature"] == "Optimize Code":
        task = "Optimize this code"
    else:
        task = "Explain this code clearly"

    placeholder = st.empty()
    full_response = ""

    with st.spinner("🤖 AI Thinking..."):
        for chunk in get_ai_response_stream(code, settings["model"], task):
            full_response += chunk
            placeholder.markdown(full_response + "▌")

    # 🔥 REMOVE streaming UI after done (prevents duplicate)
    placeholder.empty()

    reply = format_output(full_response)

    # Save chat
    st.session_state.messages.append({
        "role": "user",
        "content": code
    })

    st.session_state.messages.append({
        "role": "assistant",
        "content": reply
    })
# After getting the explanation
st.session_state.show_output = True


# ================== OUTPUT ==================
# ================== OUTPUT ==================
if st.session_state.output and st.session_state.get("show_output", True):
    st.markdown("### ⚡ Code Output")
    st.markdown(
        f'<div class="output-box">{st.session_state.output}</div>',
        unsafe_allow_html=True
    )



# ================== CHAT ==================
render_chat(
    st.session_state.messages,
    settings["language"]
)