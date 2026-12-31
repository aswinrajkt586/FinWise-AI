import os
import requests
import streamlit as st

API_URL = os.getenv("API_URL", "http://localhost:8000")


def create_conversation(title: str) -> int:
    response = requests.post(
        f"{API_URL}/conversations",
        json={"title": title[:50]},
        timeout=30
    )
    response.raise_for_status()
    return response.json()["id"]


def get_ai_response(prompt: str, conversation_id: int) -> str:
    response = requests.post(
        f"{API_URL}/chat",
        json={
            "message": prompt,
            "conversation_id": conversation_id
        },
        timeout=60
    )
    response.raise_for_status()

    reply = response.json().get("reply")

    if not reply:
        raise ValueError("Backend returned an empty AI response.")

    return reply


def render_chat():

    if "messages" not in st.session_state:
        st.session_state.messages = []

    if "conversation_id" not in st.session_state:
        st.session_state.conversation_id = None

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.write(message["content"])

    prompt = st.chat_input("Ask FinWise a question...")

    if not prompt:
        return

    try:
        with st.spinner("Thinking..."):

            if st.session_state.conversation_id is None:
                st.session_state.conversation_id = create_conversation(prompt)

            conversation_id = st.session_state.conversation_id

            st.session_state.messages.append({
                "role": "user",
                "content": prompt
            })

            reply = get_ai_response(prompt, conversation_id)

            st.session_state.messages.append({
                "role": "assistant",
                "content": reply
            })

        st.rerun()

    except (requests.exceptions.RequestException, ValueError, KeyError) as error:
        st.error(f"Unable to process your message: {error}")