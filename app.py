import streamlit as st
import re
import matplotlib.pyplot as plt

from components.sidebar import render_sidebar
from components.editor import render_editor

from utils.ai_handler import get_ai_response_stream
from utils.executor import run_code
from utils.formatter import format_output
from utils.complexity import analyze_complexity

from utils.auth import register_user, login_user
from utils.history import save_history, get_user_history



st.set_page_config(page_title="AI Code Studio Pro", layout="wide")
settings = None

# ✅ GLOBAL STYLING (NEW)
# ✅ GLOBAL STYLING (IMPROVED UI — SAFE)
st.markdown("""
<style>

/* Fix top spacing */
.block-container {
    padding-top: 1rem;
}

/* Remove unwanted top block space */
header {
    visibility: hidden;
    height: 0px;
}

footer {visibility: hidden;}

/* Background */
html, body, [data-testid="stAppViewContainer"] {
    background: linear-gradient(135deg, #0f172a, #1e293b);
    color: #f1f5f9;
}

/* Center wrapper */
.auth-wrapper {
    display: flex;
    justify-content: center;
    align-items: center;
    height: 90vh;
}

/* Card */

/* Hover */
.auth-card:hover {
    transform: translateY(-5px);
}

/* Title */
.auth-title {
    text-align: center;
    font-size: 30px;
    font-weight: 700;
    margin-bottom: 8px;
    color: #ffffff;
}

/* Subtitle */
.auth-sub {
    font-size: 20px;
    margin-bottom: 20px;
    color: #94a3b8;
    text-align: center;
}

/* Text Inputs */
.stTextInput input {
    border-radius: 10px !important;
    border: 1px solid #334155 !important;
    padding: 10px !important;
    background-color: #0f172a !important;
    color: #ffffff !important;
}

/* TEXTAREA FIX 🔥 */
.stTextArea textarea {
    border-radius: 10px !important;
    border: 1px solid #334155 !important;
    background-color: #0f172a !important;
    color: #ffffff !important;
}

/* Focus */
.stTextInput input:focus,
.stTextArea textarea:focus {
    border-color: #6366f1 !important;
    box-shadow: 0 0 0 2px rgba(99,102,241,0.3) !important;
}

/* Buttons */
.stButton > button {
    width: 100%;
    border-radius: 12px;
    height: 48px;
    font-weight: 600;
    font-size: 16px;
    background: linear-gradient(90deg, #6366f1, #8b5cf6);
    color: white;
    border: none;
    margin-top: 10px;
    transition: all 0.25s ease;
}

/* Hover */
.stButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 10px 25px rgba(99,102,241,0.5);
}

/* Tabs */
.stTabs [data-baseweb="tab"] {
    font-weight: 600;
    color: #cbd5f5;
}

.stTabs [aria-selected="true"] {
    color: #6366f1;
}
            
            /* LABEL TEXT (Email, Password) */
label {
    color: #e2e8f0 !important;
    font-weight: 500;
}

/* Placeholder text */
::placeholder {
    color: #94a3b8 !important;
    opacity: 1 !important;
}

/* Fix Streamlit label specifically */
.stTextInput label,
.stTextArea label {
    color: #e2e8f0 !important;
}

/* Ensure typed text is visible */
.stTextInput input,
.stTextArea textarea {
    color: #ffffff !important;
    caret-color: #ffffff !important;
}

/* Fix password eye icon background */
[data-testid="stTextInput"] div {
    color: white !important;
}
            
            /* FORCE SIDEBAR VISIBLE */
[data-testid="stSidebar"] {
    background: #0f172a !important;
    display: block !important;
    visibility: visible !important;
    width: 300px !important;
}

/* Sidebar content text */
[data-testid="stSidebar"] * {
    
}

/* Prevent main app from overlapping sidebar */
[data-testid="stAppViewContainer"] {
    overflow: visible !important;
}
            
            /* 🔥 SHOW SIDEBAR TOGGLE BUTTON */
button[kind="header"] {
    display: block !important;
    background: #6366f1 !important;
    color: white !important;
    border-radius: 8px !important;
    height: 40px !important;
    width: 40px !important;
    margin-left: 10px !important;
    margin-top: 10px !important;
    z-index: 9999 !important;
}

/* Hover effect */
button[kind="header"]:hover {
    background: #8b5cf6 !important;
}

/* Icon inside button */
button[kind="header"] svg {
    color: white !important;
}
            
            /* 🔥 FORCE ACE EDITOR TO OVERRIDE GLOBAL CSS */
.ace_editor, .ace_editor * {
    color: inherit !important;
}

/* Ensure proper dark theme rendering */
.ace_editor {
    background-color: #272822 !important;  /* Monokai bg */
}

/* Cursor fix */
.ace_cursor {
    color: #ffffff !important;
}




</style>
""", unsafe_allow_html=True)


# ---------------- SESSION ----------------
if "user" not in st.session_state:
    st.session_state.user = None

if "auth_mode" not in st.session_state:
    st.session_state.auth_mode = "Login"

# ---------------- LOGIN / SIGNUP ----------------
if st.session_state.user is None:

    # 🔥 vertical spacing
   

    col1, col2, col3 = st.columns([1, 1.5, 1])

    with col2:

        st.markdown('<div class="auth-card">', unsafe_allow_html=True)

        st.markdown('<div class="auth-title">🚀 AI Code Studio</div>', unsafe_allow_html=True)

        c1, c2 = st.columns(2)

        login_active = st.session_state.auth_mode == "Login"
        signup_active = st.session_state.auth_mode == "Signup"

        with c1:
            if st.button("Login", use_container_width=True,
                         type="primary" if login_active else "secondary"):
                st.session_state.auth_mode = "Login"

        with c2:
            if st.button("Signup", use_container_width=True,
                         type="primary" if signup_active else "secondary"):
                st.session_state.auth_mode = "Signup"

        st.markdown("<br>", unsafe_allow_html=True)

        # -------- LOGIN --------
        if st.session_state.auth_mode == "Login":

            st.markdown('<div class="auth-sub">Welcome Back 👋</div>', unsafe_allow_html=True)

            email = st.text_input("Email", placeholder="Enter your email")
            password = st.text_input("Password", type="password", placeholder="Enter your password")

            if st.button("Login Now", use_container_width=True):
                user_id = login_user(email, password)

                if user_id:
                    st.session_state.user = user_id
                    st.success("Login successful")
                    st.set_page_config(initial_sidebar_state="expanded")
                    st.rerun()
                else:
                    st.error("Invalid credentials")

        # -------- SIGNUP --------
        else:

            st.markdown('<div class="auth-sub">Create Account ✨</div>', unsafe_allow_html=True)

            username = st.text_input("Username", placeholder="Choose username")
            email = st.text_input("Email", placeholder="Enter your email")
            password = st.text_input("Password", type="password", placeholder="Create password")

            if st.button("Create Account", use_container_width=True):
                if register_user(username, email, password):
                    st.success("Account created! Please login.")
                    st.session_state.auth_mode = "Login"
                else:
                    st.error("User already exists or error occurred")

        st.markdown("</div>", unsafe_allow_html=True)

    st.stop()
    
# ---------------- LOGIN / SIGNUP ----------------
if st.session_state.user is None:
    # login UI
    st.stop()   # ✅ VERY IMPORTANT

# ---------------- SIDEBAR (AFTER LOGIN ONLY) ----------------
settings = None

with st.sidebar:

    if st.button("Logout"):
        st.session_state.user = None
        st.rerun()

    page = st.radio("📂 Navigation", ["Editor", "History"])

    if page == "Editor":
        settings = render_sidebar()


# ---------------- APP SESSION ----------------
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

# ================= EDITOR =================
if page == "Editor":

    st.title("🚀 AI Code Studio Pro")

    # ✅ fallback (just in case)
    if settings is None:
        settings = {"model": "phi3", "language": "python"}

    # ✅ FIX: define auto_detect
    auto_detect = st.checkbox("Auto Detect Language", value=True)

    # your existing code...

    code = render_editor(settings["language"])

    if code.strip() and auto_detect:
        detected = detect_language(code)
        if detected != "unknown" and detected != settings["language"]:
            st.session_state.language = detected
            st.success(f"Auto-detected & switched to: {detected}")

    st.info(f"Model: {settings['model']} | Language: {settings['language']}")

    tab1, tab2, tab3 = st.tabs(["🧠 Explain", "🐞 Bugs", "⚡ Optimize"])

    col1, col2, col3 = st.columns(3)

    run_btn = col1.button("⚡ Run Code")
    complex_btn = col2.button("📊 Complexity")
    clear_btn = col3.button("🗑️ Clear")

    if clear_btn:
        st.session_state.messages = []
        st.session_state.output = ""
        st.session_state.show_chat = False
        st.rerun()

    if run_btn and code:
        st.session_state.output = run_code(code, settings["language"])

    if complex_btn and code:
        fig, ax = plt.subplots()
        values = analyze_complexity(code)

        if isinstance(values, list) and values:
            ax.plot(values, marker='o')
            st.pyplot(fig)

            final_complexity = max(values)

            if final_complexity <= 1:
                level = "🟢 Low (O(1) / O(n))"
            elif final_complexity == 2:
                level = "🟡 Medium (O(n²))"
            else:
                level = "🔴 High (O(n³)+)"

            st.success(f"Overall Complexity: {level}")
        else:
            st.error("Unable to analyze complexity")

    def run_ai(task):
        placeholder = st.empty()
        full = ""

    # 🔥 STRONG PROMPTS FOR EACH TASK
        if task == "Find Bugs":
            prompt = f"""
You are an expert software debugger.

Analyze the following code and do STRICT bug detection.

Instructions:
1. Identify ALL bugs (syntax, logical, runtime)
2. Explain WHY each bug occurs
3. Provide FIXED code
4. Show output if possible

FORMAT:
### Bugs Found:
- Bug 1: ...
- Bug 2: ...

### Fixed Code:
<code>

### Explanation:
...

CODE:
{code}
"""

        elif task == "Explain Code":
            prompt = f"Explain the following code clearly step-by-step:\n{code}"

        elif task == "Optimize Code":
            prompt = f"""
Optimize the following code for:
- performance
- readability

Provide improved version + explanation.

CODE:
{code}
"""

        else:
            prompt = code

    # 🔥 STREAM RESPONSE
        with st.spinner("🤖 AI Processing..."):
            for chunk in get_ai_response_stream(
                prompt, settings["model"], task, st.session_state.messages
            ):
                full += chunk
                placeholder.markdown(full + "▌")

        placeholder.markdown(full)

        reply = format_output(full)

    # Save chat
        st.session_state.messages.append({"role": "user", "content": code})
        st.session_state.messages.append({"role": "assistant", "content": reply})

        if st.session_state.user is not None:
            save_history(st.session_state.user, code, reply, task)

        st.session_state.show_chat = True

    with tab1:
        if st.button("Explain Now"):
            run_ai("Explain Code")

    with tab2:
        if st.button("Find Bugs 🔍"):
            if code.strip():
                run_ai("Find Bugs")
            else:
                st.warning("Please enter code first!")

    with tab3:
        if st.button("Optimize"):
            run_ai("Optimize Code")

    if st.session_state.output:
        st.subheader("⚡ Output")
        st.code(st.session_state.output)

# ================= HISTORY =================
elif page == "History":

    st.title("📜 Your History")

    history_data = get_user_history(st.session_state.user)

    if not history_data:
        st.info("No history found")
    else:
        for code, response, task, time in history_data:
            with st.expander(f"{task} — {time}"):
                st.code(code)
                st.markdown(response)