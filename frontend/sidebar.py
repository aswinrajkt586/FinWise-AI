# Sidebar UI: create/select conversations and show basic navigation.
# Later, these actions will call FastAPI endpoints instead of using local placeholders.

import streamlit as st

def render_sidebar():
    with st.sidebar:
        st.header("FinWise AI")
        if st.button("＋ New chat", use_container_width=True):
            st.session_state.conversation_id = None
            st.session_state.messages = []
        st.divider()
        st.caption("Conversation history will appear here after API integration.")
