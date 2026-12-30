# Entry point for the Streamlit application.
# This file assembles the sidebar and chat screen; business logic stays in FastAPI.

import streamlit as st
from chat import render_chat
from sidebar import render_sidebar

st.set_page_config(page_title="FinWise AI", page_icon="💡", layout="wide")
st.title("FinWise AI")
st.caption("A simple AI assistant for understanding personal finance documents.")

# Keep the selected conversation ID in Streamlit session state.
if "conversation_id" not in st.session_state:
    st.session_state.conversation_id = None

render_sidebar()
render_chat()
