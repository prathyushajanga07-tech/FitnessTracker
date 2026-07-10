import streamlit as st

from database import add_sleep, get_sleep

# Login Check
if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.warning("Please login first.")
    st.stop()

st.title("😴 Sleep Tracker")

hours = st.number_input(
    "Hours Slept",
    min_value=0.0,
    max_value=24.0,
    step=0.5
)

if st.button("💾 Save Sleep"):

    add_sleep(
        st.session_state.user["id"],
        hours
    )

    st.success("Sleep record saved!")
    
st.divider()

st.subheader("😴 Sleep History")

sleep_logs = get_sleep(st.session_state.user["id"])

if sleep_logs:

    for log in sleep_logs:

        st.write(f"😴 {log['hours']} hours")

else:

    st.info("No sleep records yet.")    
