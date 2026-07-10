import streamlit as st

from database import add_water, get_water

# Login Check
if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.warning("Please login first.")
    st.stop()

st.title("💧 Water Tracker")

amount = st.number_input(
    "Water Intake (ml)",
    min_value=100,
    step=100
)

if st.button("💧 Add Water"):

    add_water(
        st.session_state.user["id"],
        amount
    )

    st.success("Water intake saved!")
    
st.divider()

st.subheader("💧 Water History")

water_logs = get_water(st.session_state.user["id"])

if water_logs:

    total = 0

    for log in water_logs:

        total += log["amount"]

        st.write(f"💧 {log['amount']} ml")

    st.success(f"Today's Total: {total} ml")

else:

    st.info("No water intake recorded yet.")