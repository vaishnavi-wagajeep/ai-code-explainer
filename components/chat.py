import streamlit as st

def render_chat(messages, language):

    for msg in messages:

        if msg["role"] == "user":
            st.markdown(
                f'<div class="user-msg">👨‍💻 {msg["content"]}</div>',
                unsafe_allow_html=True
            )

        else:
            st.markdown('<div class="bot-msg">', unsafe_allow_html=True)

            st.markdown("### 🧠 AI Explanation")

            st.markdown("#### 📊 Explanation")
            st.markdown(msg["content"])
            st.download_button(
                "📥 Download",
                msg["content"],
                file_name="explanation.txt"
            )

            st.markdown("</div>", unsafe_allow_html=True)