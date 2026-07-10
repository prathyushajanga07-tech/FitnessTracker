import streamlit as st

from database import create_tables
from auth import signup, login

create_tables()

st.set_page_config(
    page_title="Fitness Tracker",
    page_icon="💪",
    layout="wide"
)

# ---------------- Session ----------------

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "user" not in st.session_state:
    st.session_state.user = None

# ---------------- Login Screen ----------------

if not st.session_state.logged_in:

    st.title("💪 FitTrack")
    st.subheader("Your Personal Fitness Coach")

    option = st.radio(
        "Choose",
        ["Login", "Signup"]
    )

    # ---------------- LOGIN ----------------

    if option == "Login":

        email = st.text_input("Email")

        password = st.text_input(
            "Password",
            type="password"
        )

        if st.button("Login"):

            user = login(email, password)

            if user:

                st.session_state.logged_in = True
                st.session_state.user = user

                st.success("Login Successful!")

                st.rerun()

            else:
                st.error("Invalid Email or Password")

    # ---------------- SIGNUP ----------------

    else:

        name = st.text_input("Name")

        email = st.text_input("Email")

        password = st.text_input(
            "Password",
            type="password"
        )

        if st.button("Create Account"):

            success, message = signup(
                name,
                email,
                password
            )

            if success:
                st.success(message)

            else:
                st.error(message)
# Stop here if not logged in
if not st.session_state.logged_in:
    st.stop()                

# ---------------- Dashboard ----------------
import datetime

st.title("💪 FitTrack AI")

hour = datetime.datetime.now().hour

if hour < 12:
    greeting = "Good Morning ☀️"
elif hour < 17:
    greeting = "Good Afternoon 🌤️"
else:
    greeting = "Good Evening 🌙"

user = st.session_state.get("user")

if user:
    st.header(f"{greeting}, {user['name']} 👋")

st.write("Welcome back to your personal fitness tracker!")

st.divider()

col1, col2 = st.columns(2)

with col1:
    st.info("🏋 Track your daily workouts")

with col2:
    st.info("💧 Monitor your water intake")

col3, col4 = st.columns(2)

with col3:
    st.info("😴 Record your sleep")

with col4:
    st.info("🤖 Get AI-powered fitness advice")

st.divider()

st.success("🎯 Choose a page from the sidebar to begin your fitness journey!")

st.divider()

st.markdown("### 💡 Quote of the Day")

st.info(
    '"Success is the sum of small efforts repeated day in and day out."'
)