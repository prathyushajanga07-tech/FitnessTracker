import streamlit as st
import pandas as pd
import plotly.express as px

from database import (
    get_weight_history,
    get_dashboard_stats,
    get_total_water,
    get_latest_weight,
    get_latest_sleep
)

# Login Check
if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.warning("Please login first.")
    st.stop()

st.title("📊 Analytics")

user_id = st.session_state.user["id"]

# Summary Cards
stats = get_dashboard_stats(user_id)
water = get_total_water(user_id)
weight = get_latest_weight(user_id)
sleep = get_latest_sleep(user_id)

col1, col2 = st.columns(2)

with col1:
    st.metric("🏋 Workouts", stats["total_workouts"])

with col2:
    st.metric("🔥 Calories", stats["total_calories"])

col3, col4 = st.columns(2)

with col3:
    st.metric("💧 Water", f"{water['total_water']} ml")

with col4:
    if sleep:
        st.metric("😴 Sleep", f"{sleep['hours']} hrs")
    else:
        st.metric("😴 Sleep", "No Data")

if weight:
    st.metric("⚖ Current Weight", f"{weight['weight']} kg")

st.divider()

# Weight Graph
history = get_weight_history(user_id)

if history:

    df = pd.DataFrame(history,columns=["date","weight"])

    fig = px.line(
        df,
        x="date",
        y="weight",
        markers=True,
        title="Weight Progress"
    )

    st.plotly_chart(fig, use_container_width=True)

else:

    st.info("Add some weight records to view analytics.")