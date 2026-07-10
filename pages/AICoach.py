import streamlit as st

from ai import get_ai_advice
from database import (
    get_dashboard_stats,
    get_total_water,
    get_latest_sleep,
    get_latest_weight
)

# Login Check
if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.warning("Please login first.")
    st.stop()

st.title("🤖 AI Fitness Coach")

st.write("Click the button below to get personalized fitness advice.")

if st.button("🧠 Analyze My Fitness"):

    user_id = st.session_state.user["id"]

    stats = get_dashboard_stats(user_id)
    water = get_total_water(user_id)
    sleep = get_latest_sleep(user_id)
    weight = get_latest_weight(user_id)

    advice = get_ai_advice(
        stats["total_workouts"],
        stats["total_calories"],
        water["total_water"],
        sleep["hours"] if sleep else 0,
        weight["weight"] if weight else 0
    )

    st.success("Analysis Complete!")

    st.write(advice)