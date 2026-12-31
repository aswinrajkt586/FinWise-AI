
# Entry point for the FinWise AI frontend.

import streamlit as st

from chat import render_chat
from sidebar import render_sidebar

st.set_page_config(
    page_title="FinWise AI",
    page_icon="💡",
    layout="wide"
)

st.title("FinWise AI")
st.caption("Your personal AI finance assistant.")

# Store selected conversation
if "conversation_id" not in st.session_state:
    st.session_state.conversation_id = None

# Store user login status
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

# Render application
render_sidebar()
render_chat()
