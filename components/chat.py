import streamlit as st

def render_chat(messages, code, language):

    for msg in messages:

        if msg["role"] == "user":
            st.markdown(
                f'<div class="user-msg">👨‍💻 {msg["content"]}</div>',
                unsafe_allow_html=True
            )

        else:
            st.markdown('<div class="bot-msg">', unsafe_allow_html=True)

            st.markdown("### 🧠 AI Explanation")

            st.markdown("#### 💻 Your Code")
            st.code(code, language=language)

            st.markdown("#### 📊 Explanation")
            st.markdown(f"<pre style='color:#e2e8f0'>{msg['content']}</pre>", unsafe_allow_html=True)

            st.download_button(
                "📥 Download",
                msg["content"],
                file_name="explanation.txt"
            )

            st.markdown("</div>", unsafe_allow_html=True)