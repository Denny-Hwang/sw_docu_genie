"""Session state management for the SW Document Generator."""
import streamlit as st
from datetime import datetime


def init_session_state():
    """Initialize all session state variables."""
    defaults = {
        "current_page": "home",
        "doc_type": None,
        "detail_mode": "standard",
        "current_step": 0,
        "interview_data": {},
        "generated_doc": None,
        "interview_complete": False,
        "doc_history": [],
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def reset_interview():
    """Reset interview state for a new document."""
    st.session_state.current_step = 0
    st.session_state.interview_data = {}
    st.session_state.generated_doc = None
    st.session_state.interview_complete = False


def save_step_data(step_key: str, data: dict):
    """Save data from a completed interview step."""
    st.session_state.interview_data[step_key] = data


def get_step_data(step_key: str) -> dict:
    """Retrieve saved data for a specific step."""
    return st.session_state.interview_data.get(step_key, {})


def next_step():
    """Advance to the next interview step."""
    st.session_state.current_step += 1


def prev_step():
    """Go back to the previous interview step."""
    if st.session_state.current_step > 0:
        st.session_state.current_step -= 1


def go_to_step(step: int):
    """Jump to a specific step."""
    st.session_state.current_step = step


def save_to_history(doc_type: str, doc_content: str, interview_data: dict):
    """Save generated document to history."""
    entry = {
        "doc_type": doc_type,
        "content": doc_content,
        "data": interview_data.copy(),
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }
    st.session_state.doc_history.append(entry)
