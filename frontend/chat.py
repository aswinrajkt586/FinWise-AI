# Main chat UI.
# The current version is a learning scaffold; messages are local until the API is connected.

import streamlit as st

def render_chat():
    if "messages" not in st.session_state:
        st.session_state.messages = []

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.write(message["content"])

    prompt = st.chat_input("Ask FinWise a question...")
    if prompt:
        st.session_state.messages.append({"role": "user", "content": prompt})
        # TODO: POST the prompt to the FastAPI /chat endpoint.
        reply = "Backend integration comes next. Your question was: " + prompt
        st.session_state.messages.append({"role": "assistant", "content": reply})
        st.rerun()
