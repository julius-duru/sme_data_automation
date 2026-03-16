import streamlit as st
import os
from argon2 import PasswordHasher
from database import get_connection
from config import UPLOAD_DIR

ph = PasswordHasher()


def create_user_folder(user_id):
    path = f"{UPLOAD_DIR}/{user_id}"
    os.makedirs(f"{path}/uploads", exist_ok=True)
    os.makedirs(f"{path}/reports", exist_ok=True)


def signup():
    st.subheader("Signup")
    email = st.text_input("Email")
    password_hash = st.text_input("Password", type="password")

    if st.button("Register"):
        hashed = ph.hash(password_hash)
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO users(email,password_hash,role) VALUES(%s,%s,'Analyst')",
            (email, hashed),
        )
        conn.commit()
        user_id = cursor.lastrowid
        create_user_folder(user_id)
        st.success("User created")


def login():
    # If user already logged in, show logout button
    if "user_id" in st.session_state:
        st.success(f"Logged in as {st.session_state.user_id}")
        if st.button("Logout"):
            # Clear session state
            for key in ["user_id", "role"]:
                if key in st.session_state:
                    del st.session_state[key]
            st.experimental_rerun()  # Refresh the app
        return  # Skip login form if already logged in

    # Login form
    st.subheader("Login")
    email = st.text_input("Email")
    password_hash = st.text_input("Password", type="password")

    if st.button("Login"):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM users WHERE email=%s", (email,))
        user = cursor.fetchone()

        if user:
            try:
                ph.verify(user["password_hash"], password_hash)
                st.session_state.user_id = user["id"]
                st.session_state.role = user["role"]
                st.success("Login successful")
            except:
                st.error("Invalid password")
        else:
            st.error("User not found")