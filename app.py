import streamlit as st
import re
import matplotlib.pyplot as plt

from components.sidebar import render_sidebar
from components.editor import render_editor

from utils.ai_handler import get_ai_response_stream
from utils.executor import run_code
from utils.formatter import format_output
from utils.complexity import analyze_complexity

st.set_page_config(page_title="AI Code Studio Pro", layout="wide")

# ---------------- SESSION ----------------
if "messages" not in st.session_state:
    st.session_state.messages = []

if "code" not in st.session_state:
    st.session_state.code = ""

if "output" not in st.session_state:
    st.session_state.output = ""

if "show_chat" not in st.session_state:
    st.session_state.show_chat = False

# ---------------- LANGUAGE DETECTION ----------------
def detect_language(code):
    if re.search(r"#include|std::|cout", code):
        return "cpp"
    elif re.search(r"System\.out\.println|Scanner", code):
        return "java"
    elif re.search(r"def |import |print\(", code):
        return "python"
    elif re.search(r"function|console\.log", code):
        return "javascript"
    return "unknown"

# ---------------- UI ----------------
st.title("🚀 AI Code Studio Pro")

settings = render_sidebar()

auto_detect = st.toggle("🧠 Auto Detect Language", value=True)

code = render_editor(settings["language"])

# ---------------- AUTO LANGUAGE UPDATE ----------------
if code.strip() and auto_detect:
    detected = detect_language(code)

    if detected != "unknown" and detected != settings["language"]:
        st.session_state.language = detected
        st.success(f"Auto-detected & switched to: {detected}")

# ---------------- INFO ----------------
st.info(f"Model: {settings['model']} | Language: {settings['language']}")

# ---------------- TABS ----------------
tab1, tab2, tab3 = st.tabs(["🧠 Explain", "🐞 Bugs", "⚡ Optimize"])

col1, col2, col3 = st.columns(3)

run_btn = col1.button("⚡ Run Code")
complex_btn = col2.button("📊 Complexity")
clear_btn = col3.button("🗑️ Clear")

# CLEAR
if clear_btn:
    st.session_state.messages = []
    st.session_state.output = ""
    st.session_state.show_chat = False
    st.rerun()

# RUN
if run_btn and code:
    st.session_state.output = run_code(code, settings["language"])

# ---------------- COMPLEXITY ----------------
if complex_btn and code:
    st.subheader("📊 Complexity Graph")

    result = analyze_complexity(code)
    values = []

    for line in result.split("\n"):
        if "Complexity:" in line:
            values.append(int(line.split(":")[1].strip()))

    if values:
        plt.figure()
        plt.plot(values)
        st.pyplot(plt)
    else:
        st.warning("No complexity data")

# ---------------- AI RUN ----------------
def run_ai(task):
    placeholder = st.empty()
    full = ""

    with st.spinner("🤖 AI Processing..."):
        for chunk in get_ai_response_stream(
            code,
            settings["model"],
            task,
            st.session_state.messages
        ):
            full += chunk
            placeholder.markdown(full + "▌")

    placeholder.markdown(full)

    reply = format_output(full)

    st.session_state.messages.append({"role": "user", "content": code})
    st.session_state.messages.append({"role": "assistant", "content": reply})

    # 👇 show chat only after action
    st.session_state.show_chat = True


# ---------------- TAB LOGIC ----------------
with tab1:
    if st.button("Explain Now"):
        run_ai("Explain Code")

with tab2:
    st.warning("Detecting bugs and fixing code...")
    if st.button("Find Bugs"):
        run_ai("Find Bugs")

with tab3:
    st.success("Optimizing code for performance...")
    if st.button("Optimize"):
        run_ai("Optimize Code")

# ---------------- OUTPUT ----------------
if st.session_state.output:
    st.subheader("⚡ Output")
    st.code(st.session_state.output)

# ---------------- SIDEBAR CHAT ----------------
if st.session_state.show_chat:
    with st.sidebar:
        st.markdown("## 💬 Chat History")
        for msg in st.session_state.messages[-6:]:
            role = "🧑" if msg["role"] == "user" else "🤖"
            st.markdown(f"{role}: {msg['content'][:120]}...")