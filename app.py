import streamlit as st
from auth import login, signup  # make sure signup function is implemented in auth.py

st.set_page_config(
    page_title="AI BI Platform",
    layout="wide"
)

# ------------------------------
# User Authentication
# ------------------------------
if "user_id" not in st.session_state:

    # Let user choose between login or signup
    action = st.sidebar.radio("Choose action:", ("Login", "Sign Up"))

    if action == "Login":
        login()
    elif action == "Sign Up":
        signup()

else:
    # User is logged in
    st.sidebar.success(f"Logged in as {st.session_state['user_id']}")
    st.write("Welcome to the AI BI Platform!")

    # Add Logout button
    if st.sidebar.button("Logout"):
        # Clear user session
        for key in ["user_id", "role"]:
            if key in st.session_state:
                del st.session_state[key]

        # Reset query parameters to force app refresh
        st.query_params.clear()
    