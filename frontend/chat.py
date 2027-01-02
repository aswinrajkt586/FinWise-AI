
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


def upload_document(uploaded_file, conversation_id: int):
    response = requests.post(
        f"{API_URL}/documents",
        data={
            "conversation_id": conversation_id
        },
        files={
            "file": (
                uploaded_file.name,
                uploaded_file.getvalue(),
                uploaded_file.type
            )
        },
        timeout=120
    )

    if not response.ok:
        raise ValueError(
            f"Upload failed ({response.status_code}): "
            f"{response.text}"
        )

    return response.json()

def render_chat():

    if "messages" not in st.session_state:
        st.session_state.messages = []

    if "conversation_id" not in st.session_state:
        st.session_state.conversation_id = None

    # Display conversation messages
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.write(message["content"])

    # Chat input with multiple file attachments
    prompt = st.chat_input(
        "Ask FinWise anything about your finances...",
        accept_file="multiple",
        file_type=["pdf", "jpg", "jpeg", "png", "xlsx", "csv"]
    )

    if prompt is None:
        return

    user_message = prompt.text.strip()
    uploaded_files = prompt.files

    if not user_message and not uploaded_files:
        return

    try:
        with st.spinner("Processing your message..."):

            # Create conversation if one doesn't exist
            if st.session_state.conversation_id is None:
                title = user_message or uploaded_files[0].name

                st.session_state.conversation_id = (
                    create_conversation(title)
                )

            conversation_id = st.session_state.conversation_id

            # Save and display user message
            if user_message:
                st.session_state.messages.append({
                    "role": "user",
                    "content": user_message
                })

            # Upload and index documents
            for uploaded_file in uploaded_files:

                result = upload_document(
                    uploaded_file,
                    conversation_id
                )

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": (
                        f"Document indexed: {result['filename']}\n\n"
                        f"Characters extracted: "
                        f"{result['characters_extracted']}\n\n"
                        f"Chunks indexed: {result['chunks_indexed']}"
                    )
                })

            # Get AI response
            if user_message:
                reply = get_ai_response(
                    user_message,
                    conversation_id
                )

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": reply
                })

        st.rerun()

    except (
        requests.exceptions.RequestException,
        ValueError,
        KeyError
    ) as error:

        st.error(f"Unable to process your message: {error}")
