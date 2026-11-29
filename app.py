import re

import pandas as pd
import streamlit as st

from database import create_table, login, signup

st.set_page_config(page_title="Smart Human Verification System")
create_table()

if "user" not in st.session_state:
    st.session_state.user = None


def signup_page():
    st.header("Sign Up")
    with st.form("signup"):
        name = st.text_input("Name")
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")
        confirm = st.text_input("Confirm Password", type="password")
        clicked = st.form_submit_button("Sign Up")
    if clicked:
        if not name.strip() or not email.strip() or not password:
            st.error("Please fill in all fields.")
        elif not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email.strip()):
            st.error("Enter a valid email.")
        elif (len(password) < 8 or not re.search(r"[A-Za-z]", password)
              or not re.search(r"\d", password)):
            st.error("Use at least 8 characters with a letter and a number.")
        elif password != confirm:
            st.error("Passwords do not match.")
        elif signup(name, email, password):
            st.success("Account created. Now select Login in the sidebar.")
        else:
            st.error("This email is already registered.")


def login_page():
    st.header("Login")
    with st.form("login"):
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")
        clicked = st.form_submit_button("Login")
    if clicked:
        if not email.strip() or not password:
            st.error("Enter your email and password.")
            return
        name = login(email, password)
        if name:
            st.session_state.user = name
            st.rerun()
        else:
            st.error("Incorrect email or password.")


def home_page():
    st.header("Dashboard")
    st.write(f"Welcome, {st.session_state.user}!")
    st.write("This project classifies online accounts as Human or Bot.")


def charts_page():
    st.header("Charts (Dummy Data)")
    data = pd.DataFrame(
        {"Accounts": [120, 80]}, index=["Human", "Bot"])
    st.dataframe(data)
    st.bar_chart(data)


def verification_page():
    st.header("Human Verification")
    st.info("Simulated prediction using fixed rules, not a trained model.")
    with st.form("verify"):
        photo = st.checkbox("Has a profile photo")
        phone = st.checkbox("Phone number is verified")
        age = st.number_input("Account age (days)", 0, 10000, 100)
        posts = st.slider("Posts per day", 0, 200, 5)
        clicked = st.form_submit_button("Start Verification")
    if clicked:
        score = 0
        if not photo:
            score += 25
        if not phone:
            score += 25
        if age < 30:
            score += 25
        if posts > 50:
            score += 25
        if score >= 50:
            st.error("Verification result: Bot")
        else:
            st.success("Verification result: Human")
        st.write(f"Demo bot score: {score}/100")


st.title("Smart Human Verification System")

if st.session_state.user is None:
    choice = st.sidebar.radio("Account", ["Login", "Sign Up"])
    if choice == "Login":
        login_page()
    else:
        signup_page()
else:
    pages = {"Home": home_page, "Charts": charts_page,
             "Verification": verification_page}
    choice = st.sidebar.radio("Navigation", list(pages))
    if st.sidebar.button("Logout"):
        st.session_state.clear()
        st.rerun()
    pages[choice]()