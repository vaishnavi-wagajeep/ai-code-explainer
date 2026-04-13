import streamlit as st


def render_chat(messages):

    st.subheader("💬 Chat History")

    for msg in messages:
        if msg["role"] == "user":
            st.markdown(f"🧑 **You:**\n```{msg['content']}```")
        else:
            st.markdown(f"🤖 **AI:**\n{msg['content']}")