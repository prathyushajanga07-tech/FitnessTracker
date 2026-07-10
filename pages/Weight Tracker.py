import streamlit as st
from database import add_weight, get_weight

# Login Check
if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.warning("Please login first.")
    st.stop()

st.title("⚖️ Weight Tracker")

weight = st.number_input(
    "Current Weight (kg)",
    min_value=20.0,
    max_value=300.0,
    step=0.1
)

if st.button("💾 Save Weight"):

    add_weight(
        st.session_state.user["id"],
        weight
    )

    st.success("Weight saved successfully!")
st.divider()

st.subheader("⚖️ Weight History")

weight_logs = get_weight(st.session_state.user["id"])

if weight_logs:

    latest = weight_logs[0]

    st.success(f"Current Weight: {latest['weight']} kg")

    for log in weight_logs:

        st.write(f"⚖️ {log['weight']} kg")

else:

    st.info("No weight records yet.")    