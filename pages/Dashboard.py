import streamlit as st
import pandas as pd
import plotly.express as px

from database import (
    get_dashboard_stats,
    get_workouts,
    get_total_water,
    get_latest_sleep,
    get_latest_weight
)

# Check login first
if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.warning("Please login first.")
    st.stop()

# Get user data
stats = get_dashboard_stats(st.session_state.user["id"])
workouts = get_workouts(st.session_state.user["id"])
water = get_total_water(st.session_state.user["id"])
sleep = get_latest_sleep(st.session_state.user["id"])
weight = get_latest_weight(st.session_state.user["id"])

st.title("💪 FitTrack AI")

st.subheader(f"Welcome, {st.session_state.user['name']} 👋")

st.write("Here's your fitness summary.")

# ==========================
# Metrics
# ==========================

col1, col2 = st.columns(2)

with col1:
    st.metric(
        "🏋 Total Workouts",
        stats["total_workouts"]
    )

with col2:
    st.metric(
        "🔥 Total Calories Burned",
        stats["total_calories"]
    )

col3, col4 = st.columns(2)

with col3:
    st.metric(
    "💧 Water",
    f"{water['total_water']} ml"
)
with col4:
    if sleep:
       st.metric(
        "😴 Sleep",
        f"{sleep['hours']} hrs"
    )
    else:
       st.metric(
        "😴 Sleep",
        "No Data"
    )

st.divider()

# ==========================
# Progress
# ==========================

st.subheader("🎯 Goal Progress")

progress = min(len(workouts) * 20, 100)

st.progress(progress)

st.write(f"{progress}% of your workout goal completed.")

st.divider()

# ==========================
# Weekly Steps Chart
# ==========================

df = pd.DataFrame({
    "Day": ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],
    "Steps": [4500, 6200, 8000, 7100, 9200, 10000, 6200]
})

fig = px.line(
    df,
    x="Day",
    y="Steps",
    markers=True,
    title="Weekly Steps"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

st.divider()

# ==========================
# Latest Workout
# ==========================

st.subheader("🏋 Latest Workout")

if workouts:

    latest = workouts[0]

    st.success(f"💪 {latest['exercise']}")

    st.write(f"**Sets:** {latest['sets']}")
    st.write(f"**Reps:** {latest['reps']}")
    st.write(f"**Duration:** {latest['duration']} mins")
    st.write(f"**Calories:** {latest['calories']} kcal")

else:

    st.info("No workouts logged yet.")

st.divider()

# ==========================
# Logout
# ==========================

if st.button("Logout"):
    st.session_state.logged_in = False
    st.session_state.user = None
    st.rerun()
from datetime import date

st.caption(f"📅 {date.today().strftime('%d %B %Y')}")