import os
import requests
import streamlit as st

API_URL = os.getenv("API_URL", "http://localhost:8000")


def get_conversations():
    response = requests.get(
        f"{API_URL}/conversations/1",
        timeout=30
    )
    response.raise_for_status()
    return response.json()


def get_messages(conversation_id: int):
    response = requests.get(
        f"{API_URL}/messages/{conversation_id}",
        timeout=30
    )
    response.raise_for_status()
    return response.json()


def render_sidebar():
    with st.sidebar:

        st.markdown("""
            <style>
            section[data-testid="stSidebar"] button {
                background: transparent !important;
                border: 1px solid transparent !important;
                box-shadow: none !important;
                text-align: left !important;
                transition: border 0.15s ease;
            }

            section[data-testid="stSidebar"] button:hover {
                background: transparent !important;
                border: 1px solid #777777 !important;
            }
            </style>
        """, unsafe_allow_html=True)

        st.header("FinWise AI")

        if st.button("＋ New chat", use_container_width=True):
            st.session_state.conversation_id = None
            st.session_state.messages = []
            st.rerun()

        st.divider()
        st.caption("Chat History")

        try:
            conversations = sorted(
                get_conversations(),
                key=lambda conversation: conversation["created_at"],
                reverse=True
)

            for conversation in conversations:
                if st.button(
                    conversation["title"],
                    key=f"chat_{conversation['id']}",
                    use_container_width=True
                ):
                    messages = get_messages(conversation["id"])

                    st.session_state.conversation_id = conversation["id"]
                    st.session_state.messages = [
                        {
                            "role": message["role"],
                            "content": message["content"]
                        }
                        for message in messages
                    ]

                    st.rerun()

        except requests.exceptions.RequestException as error:
            st.error(f"Unable to load history: {error}")