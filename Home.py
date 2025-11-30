from app_backend import init_db
init_db()   # <-- required to create the database
7

import streamlit as st
from app_backend import init_db, register_user, login_user

# Initialize DB on startup
init_db()

st.set_page_config(page_title="Login / Register", page_icon="🔑", layout="centered")

# Session state 
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "username" not in st.session_state:
    st.session_state.username = ""

st.title("🔐 Welcome")

# If already logged in
if st.session_state.logged_in:
    st.success(f"Logged in as **{st.session_state.username}**")
    if st.button("Go to dashboard"):
        st.switch_page("pages/1_Dashboard.py")
    st.stop()

# Tabs 
tab_login, tab_register = st.tabs(["Login", "Register"])

# LOGIN TAB
with tab_login:
    st.subheader("Login")

    login_username = st.text_input("Username")
    login_password = st.text_input("Password", type="password")

    if st.button("Log in", type="primary"):
        if login_user(login_username, login_password):
            st.session_state.logged_in = True
            st.session_state.username = login_username
            st.success("Login successful!")
            st.switch_page("pages/1_Dashboard.py")
        else:
            st.error("Invalid username or password.")

# REGISTER TAB
with tab_register:
    st.subheader("Register")

    new_username = st.text_input("Choose a username")
    new_password = st.text_input("Choose a password", type="password")
    confirm_password = st.text_input("Confirm password", type="password")

    if st.button("Create account"):
        if not new_username or not new_password:
            st.warning("Please fill in all fields.")
        elif new_password != confirm_password:
            st.error("Passwords do not match.")
        else:
            ok, msg = register_user(new_username, new_password)
            if ok:
                st.success(msg)
            else:
                st.error(msg)
